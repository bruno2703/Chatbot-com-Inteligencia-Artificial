import unittest

from app.texto_simples import texto_simples


class TestTextoSimples(unittest.TestCase):
    def test_limpa_tabela_e_preserva_numeros_e_unidades(self):
        entrada = "## Colheita\n| **Massa** | *Data* |\n| --- | --- |\n| 2,5 kg | 12/04 |\n*****"
        self.assertEqual(texto_simples(entrada), "Colheita\nMassa · Data\n2,5 kg · 12/04")

    def test_preserva_passos_e_multiplicacao(self):
        self.assertEqual(texto_simples("1. Use 2 * 3.\n2. Meça."), "1. Use 2 * 3.\n2. Meça.")
