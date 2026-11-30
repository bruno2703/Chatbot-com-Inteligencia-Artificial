"""Índice lexical em memória, construído com os mesmos trechos usados pelo Chroma."""
import re
import sqlite3
import unicodedata

from langchain_core.documents import Document


PALAVRA = re.compile(r"[^\W\d_]+", re.UNICODE)
COMUNS = set("para como qual quais que dos das uma com por meu minha meus minhas posso fazer serve sobre segundo manual manuais".split())


def normalizar(palavra):
    return "".join(c for c in unicodedata.normalize("NFD", palavra.lower())
                   if not unicodedata.combining(c))


def remocoes(palavra):
    return {palavra[:i] + palavra[i + 1:] for i in range(len(palavra))}


class BuscaLexical:
    def __init__(self, colecao):
        self.db = sqlite3.connect(":memory:", check_same_thread=False)
        self.db.execute("CREATE VIRTUAL TABLE trechos USING fts5(texto, fonte UNINDEXED)")
        offset = 0
        while True:
            lote = colecao.get(limit=256, offset=offset, include=["documents", "metadatas"])
            entradas = [(texto, (meta or {}).get("fonte", "")) for texto, meta
                        in zip(lote["documents"], lote["metadatas"])]
            self.db.executemany("INSERT INTO trechos VALUES (?, ?)", entradas)
            if len(entradas) < 256:
                break
            offset += len(entradas)
        self.db.execute("CREATE VIRTUAL TABLE vocab USING fts5vocab(trechos, 'row')")
        self.vocab = dict(self.db.execute("SELECT term, doc FROM vocab"))
        self.variantes = {}
        for termo, frequencia in self.vocab.items():
            if frequencia >= 2 and 5 <= len(termo) <= 28:
                for variante in remocoes(termo):
                    self.variantes.setdefault(variante, set()).add(termo)
        self.db.commit()

    def corrigir(self, consulta):
        def palavra(match):
            original = match.group()
            termo = normalizar(original)
            if termo in self.vocab or not 5 <= len(termo) <= 28:
                return original
            candidatos = set(self.variantes.get(termo, ()))
            for variante in remocoes(termo):
                if self.vocab.get(variante, 0) >= 2:
                    candidatos.add(variante)
                for outro in self.variantes.get(variante, ()):
                    if len(outro) != len(termo):
                        continue
                    diferem = [i for i, (a, b) in enumerate(zip(outro, termo)) if a != b]
                    if len(diferem) == 1 or (len(diferem) == 2 and diferem[1] == diferem[0] + 1
                            and outro[diferem[0]:diferem[1]+1] == termo[diferem[0]:diferem[1]+1][::-1]):
                        candidatos.add(outro)
            return candidatos.pop() if len(candidatos) == 1 else original
        return PALAVRA.sub(palavra, consulta)

    def buscar(self, consulta):
        termos = [normalizar(t) for t in PALAVRA.findall(consulta)]
        termos = [t for t in dict.fromkeys(termos) if len(t) >= 3 and t not in COMUNS][:20]
        if not termos:
            return []
        sql = "SELECT texto, fonte FROM trechos WHERE trechos MATCH ? ORDER BY bm25(trechos), rowid LIMIT 10"
        return [Document(page_content=texto, metadata={"fonte": fonte}) for texto, fonte
                in self.db.execute(sql, (" OR ".join(termos),))]


def combinar(semanticos, lexicais):
    if not lexicais:
        return semanticos
    pontos, documentos = {}, {}
    for lista in (semanticos, lexicais):
        vistos = set()
        for posicao, doc in enumerate(lista, 1):
            chave = (doc.page_content, doc.metadata.get("fonte"))
            if chave in vistos:
                continue
            vistos.add(chave)
            documentos.setdefault(chave, doc)
            pontos[chave] = pontos.get(chave, 0) + 1 / (12 + posicao)
    return [documentos[k] for k in sorted(pontos, key=pontos.get, reverse=True)[:10]]
