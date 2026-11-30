"""Formatação de saída para clientes que exibem texto simples."""
import re


def texto_simples(resposta):
    linhas = []
    for linha in resposta.splitlines():
        linha = linha.strip()
        if re.fullmatch(r"[-*_|:\s]{3,}", linha):
            continue
        if linha.startswith("|") and linha.endswith("|"):
            linha = " · ".join(c.strip() for c in linha.strip("|").split("|") if c.strip())
        linha = re.sub(r"^#{1,6}\s+|^\*\s+", "", linha)
        linha = re.sub(r"(\*{1,3}|__)(?=\S)(.+?)(?<=\S)\1", r"\2", linha)
        linha = re.sub(r"\s*\|{2,}\s*", " ", linha)
        linhas.append(linha)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(linhas)).strip()
