import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from app.cota import CotaEmEspera, JanelaCota


class TestJanelaCota(unittest.TestCase):
    def test_reutiliza_espera_entre_chains_e_volta_a_consultar(self):
        janela = JanelaCota()
        erro = Exception("indisponível")
        erro.status_code = 429
        erro.response = SimpleNamespace(headers={"Retry-After": "40"})
        remota = Mock()
        remota.invoke.side_effect = erro
        segunda = Mock()
        with patch("app.cota.time.monotonic", return_value=100):
            with self.assertRaises(Exception) as real:
                janela.consultar(remota, {})
            self.assertIs(real.exception, erro)
        with patch("app.cota.time.monotonic", return_value=115):
            with self.assertRaises(CotaEmEspera) as bloqueada:
                janela.consultar(segunda, {})
            self.assertEqual(bloqueada.exception.retry_after, "25")
            segunda.invoke.assert_not_called()
        with patch("app.cota.time.monotonic", return_value=140):
            janela.consultar(segunda, {})
            segunda.invoke.assert_called_once()
