"""Testes da busca de continuações sem rede ou modelos externos."""

import unittest
from app.cota import JanelaCota
from unittest.mock import Mock

from langchain_core.messages import AIMessage
from app.rag_engine import ApiculturaRAG


class TestContextualSearch(unittest.TestCase):
    def setUp(self):
        self.engine = ApiculturaRAG.__new__(ApiculturaRAG)
        self.engine.cota = JanelaCota()
        self.engine.vector_store = Mock()
        self.engine.vector_store.get.return_value = {"documents": [], "metadatas": []}
        self.engine.lexical = Mock()
        self.engine.lexical.corrigir.side_effect = lambda consulta: consulta
        self.engine.lexical.buscar.return_value = []
        self.engine.retriever = Mock()
        self.engine.retriever.invoke.return_value = []
        self.engine.selecao_chain = Mock()
        self.engine.selecao_chain.invoke.return_value = AIMessage(content='{"evidencias":[1]}')
        self.engine.rag_chain = Mock()
        self.engine.rag_chain.invoke.return_value = AIMessage(content='{"resposta":"Resposta","evidencias":[1]}')
        self.engine.revisao_chain = Mock()
        self.engine.revisao_chain.invoke.return_value = AIMessage(content='{"fiel":true,"trecho":0,"citacao":""}')
        self.engine.geral_chain = Mock()
        self.engine.geral_chain.invoke.return_value = AIMessage(content="Resposta")
        self.engine.rewrite_chain = Mock()
        self.history = [("Para que serve o fumigador?", "Para controlar a agressividade.")]

    def test_pergunta_de_finalidade_recupera_definicao_mesmo_com_erro_de_ditado(self):
        trecho = "* Fumigador, para controlar a agressividade das abelhas;"
        self.engine.vector_store.get.return_value = {
            "documents": ["Fumigador grande | Unidade", trecho],
            "metadatas": [{"fonte": "precos.md"}, {"fonte": "manual_apicultura.md"}],
        }
        for pergunta in ("Para que serve o fumigador", "«Para que serve o fumigador?»", "para que serve formigador"):
            with self.subTest(pergunta=pergunta):
                resultado = self.engine.gerar_resposta(pergunta)
                argumentos = self.engine.rag_chain.invoke.call_args.args[0]
                self.assertEqual(argumentos["question"], pergunta)
                self.assertIn(trecho, argumentos["context"])
                self.assertEqual(resultado["fontes"], ["manual_apicultura.md"])
                self.assertIn({"$contains": "fumigador"}, self.engine.vector_store.get.call_args.kwargs["where_document"]["$or"])

    def test_correcao_de_uma_palavra_recupera_a_intencao_anterior(self):
        historico = [("como pegar meu", "Qual produto você quer colher?")]
        self.engine.rewrite_chain.invoke.return_value = "Como realizar a colheita do mel?"
        self.engine.gerar_resposta("Mel", historico)
        self.assertIn("como pegar meu", self.engine.rewrite_chain.invoke.call_args.args[0]["history"])
        self.engine.retriever.invoke.assert_called_once_with("Como realizar a colheita do mel?")

    def test_follow_up_rewrites_search_but_preserves_the_original_question(self):
        question = "O que posso queimar nele?"
        query = "Que materiais posso queimar no fumigador?"
        self.engine.rewrite_chain.invoke.return_value = query

        self.engine.gerar_resposta(question, self.history)

        self.engine.retriever.invoke.assert_called_once_with(query)
        answer_args = self.engine.geral_chain.invoke.call_args.args[0]
        self.assertEqual(answer_args["question"], question)
        self.assertIn(self.history[0][0], self.engine.rewrite_chain.invoke.call_args.args[0]["history"])

    def test_personal_pronoun_uses_the_recent_history(self):
        self.engine.rewrite_chain.invoke.return_value = "Para que serve o fumigador?"

        self.engine.gerar_resposta("Para que ele serve?", self.history)

        self.engine.retriever.invoke.assert_called_once_with("Para que serve o fumigador?")

    def test_new_subject_uses_the_original_query(self):
        question = "Quais insetos polinizam as plantas da Caatinga?"

        self.engine.gerar_resposta(question, self.history)

        self.engine.rewrite_chain.invoke.assert_not_called()
        self.engine.retriever.invoke.assert_called_once_with(question)

    def test_without_history_does_not_try_to_resolve_the_reference(self):
        question = "O que posso queimar nele?"

        self.engine.gerar_resposta(question)

        self.engine.rewrite_chain.invoke.assert_not_called()
        self.engine.retriever.invoke.assert_called_once_with(question)

    def test_reformulation_failures_and_invalid_responses_keep_original_query(self):
        question = "O que posso queimar nele?"

        for result in (TimeoutError(), "", "linha um\nlinha dois", "a" * 351):
            with self.subTest(result=result):
                self.engine.retriever.reset_mock()
                self.engine.rewrite_chain.invoke.side_effect = None
                if isinstance(result, Exception):
                    self.engine.rewrite_chain.invoke.side_effect = result
                else:
                    self.engine.rewrite_chain.invoke.return_value = result

                self.assertTrue(self.engine.gerar_resposta(question, self.history)["sucesso"])

                self.engine.retriever.invoke.assert_called_once_with(self.history[0][0] + " " + question)

    def test_correcao_curta_preserva_procedimento_sem_servico_de_reformulacao(self):
        self.engine.rewrite_chain.invoke.side_effect = TimeoutError()
        consulta = self.engine._consulta_de_busca("Mel", [("como pegar meu?", "Qual produto?")])
        self.assertEqual(consulta, "como pegar Mel")
