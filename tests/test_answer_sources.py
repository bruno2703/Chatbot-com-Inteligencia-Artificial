"""Contrato de geração e de atribuição de fontes, sem chamadas externas."""
import json
import unittest
from unittest.mock import Mock

from langchain_core.documents import Document
from langchain_core.messages import AIMessage
from app.cota import JanelaCota
from app.rag_engine import ApiculturaRAG, AVISO_SEM_MANUAL


class TestAnswerSources(unittest.TestCase):
    def setUp(self):
        self.motor = ApiculturaRAG.__new__(ApiculturaRAG)
        self.motor.cota = JanelaCota()
        self.motor.lexical = Mock()
        self.motor.lexical.corrigir.side_effect = lambda q: q
        self.motor.lexical.buscar.return_value = []
        self.motor.retriever = Mock()
        self.motor.retriever.invoke.return_value = [
            Document(page_content="Trecho alfa", metadata={"fonte": "a.md"}),
            Document(page_content="Trecho beta", metadata={"fonte": "b.md"}),
        ]
        self.motor.selecao_chain = Mock()
        self.motor.selecao_chain.invoke.return_value = AIMessage(content='{"evidencias":[2]}')
        self.motor.rag_chain = Mock()
        self.motor.revisao_chain = Mock()
        self.motor.revisao_chain.invoke.return_value = AIMessage(content='{"fiel":true,"trecho":0,"citacao":""}')
        self.motor.geral_chain = Mock()
        self.motor.geral_chain.invoke.return_value = AIMessage(content="Orientação geral")

    def documentada(self, resposta, evidencias):
        self.motor.rag_chain.invoke.return_value = AIMessage(content=json.dumps(
            {"resposta": resposta, "evidencias": evidencias}
        ))

    def test_exibe_apenas_a_fonte_citada(self):
        self.documentada("Orientação", [1])
        resultado = self.motor.gerar_resposta("Pergunta")
        self.assertEqual(resultado, {"resposta": "Orientação", "fontes": ["b.md"], "sucesso": True})
        self.assertNotIn("Trecho alfa", self.motor.rag_chain.invoke.call_args.args[0]["context"])
        self.motor.geral_chain.invoke.assert_not_called()

    def test_revisao_troca_afirmacao_sem_base_por_citacao_verificada(self):
        self.documentada("Texto com detalhe a mais", [1])
        self.motor.revisao_chain.invoke.return_value = AIMessage(content='{"fiel":false,"trecho":1,"citacao":"Trecho beta"}')
        resultado = self.motor.gerar_resposta("Pergunta")
        self.assertTrue(resultado["resposta"].endswith("Trecho beta"))
        self.assertEqual(resultado["fontes"], ["b.md"])

    def test_sem_apoio_gera_nova_resposta_sem_enviar_os_trechos(self):
        self.documentada("", [])
        resultado = self.motor.gerar_resposta("Pergunta")
        self.assertEqual(resultado["resposta"], AVISO_SEM_MANUAL + "\n\nOrientação geral")
        self.assertEqual(resultado["fontes"], [])
        self.assertEqual(self.motor.geral_chain.invoke.call_args.args[0], {"question": "Pergunta", "history": ""})

    def test_sem_resultados_consulta_modelo_inclusive_para_medicao_pessoal(self):
        self.motor.retriever.invoke.return_value = []
        resultado = self.motor.gerar_resposta("Quantos quilos rendeu minha caixa?")
        self.assertTrue(resultado["sucesso"])
        self.motor.geral_chain.invoke.assert_called_once()
        self.motor.rag_chain.invoke.assert_not_called()

    def test_recusa_atribuir_fonte_invalida(self):
        for evidencia in (3, 0, "2"):
            with self.subTest(evidencia=evidencia):
                self.documentada("Orientação", [evidencia])
                self.assertFalse(self.motor.gerar_resposta("Pergunta")["sucesso"])

    def test_passagens_irrelevantes_nao_entram_na_geracao(self):
        self.motor.selecao_chain.invoke.return_value = AIMessage(content='{"evidencias":[]}')
        resultado = self.motor.gerar_resposta("Pergunta")
        self.motor.rag_chain.invoke.assert_not_called()
        self.assertEqual(resultado["resposta"], AVISO_SEM_MANUAL + "\n\nOrientação geral")

    def test_cada_paragrafo_conserva_a_secao_correspondente(self):
        doc = Document(page_content="## Uso dentro\n\nPrimeira função.\n\n## Uso fora\nOutra função.",
                       metadata={"fonte": "manual.md"})
        a, b = self.motor._passagens([doc])
        self.assertEqual(a.page_content, "Uso dentro\nPrimeira função.")
        self.assertEqual(b.page_content, "Uso fora\nOutra função.")

    def test_falha_na_busca_nao_vira_ausencia_de_evidencia(self):
        self.motor.retriever.invoke.side_effect = RuntimeError()
        self.assertFalse(self.motor.gerar_resposta("Pergunta")["sucesso"])
        self.motor.geral_chain.invoke.assert_not_called()

    def test_cota_na_geracao_com_e_sem_apoio(self):
        erro = Exception()
        erro.status_code = 429
        erro.retry_after = "23"
        for com_trechos in (True, False):
            with self.subTest(com_trechos=com_trechos):
                if not com_trechos:
                    self.motor.retriever.invoke.return_value = []
                self.motor.geral_chain.invoke.side_effect = erro
                self.motor.rag_chain.invoke.side_effect = erro
                resultado = self.motor.gerar_resposta("O que é uma tela excluidora?")
                self.assertFalse(resultado["sucesso"])
                self.assertEqual(resultado["status"], 429)
                self.assertEqual(resultado["retry_after"], "23")
