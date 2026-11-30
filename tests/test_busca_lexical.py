import unittest
from unittest.mock import Mock
from app.busca_lexical import BuscaLexical, combinar


class TestBuscaLexical(unittest.TestCase):
    def test_erros_consulta_e_fonte(self):
        colecao = Mock()
        colecao.get.return_value = {
            "documents": ["Fumigador na colmeia. Colheita do mel", "Use o fumigador na colmeia."],
            "metadatas": [{"fonte": "A"}, {"fonte": "B"}],
        }
        busca = BuscaLexical(colecao)
        self.assertEqual(busca.corrigir("furmigador na colmeai"), "fumigador na colmeia")
        self.assertEqual(busca.corrigir("mel 2 kg"), "mel 2 kg")
        resultado = busca.buscar("colheita")
        self.assertEqual(resultado[0].metadata["fonte"], "A")
        self.assertEqual(combinar(resultado, resultado), resultado)
