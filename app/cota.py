"""Respeita a janela informada pelo provedor sem interromper a busca local."""
import math
import threading
import time


class CotaEmEspera(Exception):
    status_code = 429

    def __init__(self, segundos):
        super().__init__("Aguardando o limite do provedor")
        self.retry_after = str(segundos)


class JanelaCota:
    def __init__(self):
        self.ate = 0.0
        self.lock = threading.Lock()

    def consultar(self, chain, dados):
        with self.lock:
            restante = math.ceil(self.ate - time.monotonic())
        if restante > 0:
            raise CotaEmEspera(restante)
        try:
            return chain.invoke(dados)
        except Exception as erro:
            resposta = getattr(erro, "response", None)
            if getattr(erro, "status_code", None) == 429 and resposta is not None:
                valor = resposta.headers.get("retry-after") or resposta.headers.get("Retry-After")
                try:
                    segundos = float(valor)
                except (ValueError, TypeError):
                    segundos = 0
                if 0 < segundos <= 86400:
                    with self.lock:
                        self.ate = max(self.ate, time.monotonic() + segundos)
            raise
