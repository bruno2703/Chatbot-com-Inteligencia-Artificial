# --- Ajustes PARA O RENDER (Injetar SQLite atualizado) ---
# Só funciona no Linux (Render), no Windows usa o SQLite nativo
try:
    __import__('pysqlite3')
    import sys
    sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')
except ModuleNotFoundError:
    pass  # Windows: usa sqlite3 padrão
# ------------------------------------------------------

from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.rag_engine import ApiculturaRAG

# 1. Definição dos Modelos de Dados (Entrada e Saída)
class PerguntaRequest(BaseModel):
    texto: str
    history: List[List[str]] = []  # Ex: [ ["user", "oi"], ["bot", "ola"] ]

class RespostaResponse(BaseModel):
    resposta: str
    fontes: list[str]

# 2. Inicialização da API
app = FastAPI(
    title="API TCC Apicultura",
    description="Backend RAG para suporte técnico a apicultores do Semiárido.",
    version="1.0.0"
)

# 3. Carregar o Motor RAG (Variável Global)
# Carregamos aqui para que ele fique na memória esperando as perguntas
motor_rag = None

@app.on_event("startup")
async def startup_event():
    """Executado quando o servidor liga."""
    global motor_rag
    print("Iniciando servidor API...")
    try:
        motor_rag = ApiculturaRAG()
    except Exception as e:
        print(f"Erro fatal ao iniciar RAG: {e}")
        raise

# 4. O Endpoint (A 'Tomada')
@app.post("/chat", response_model=RespostaResponse)
async def chat_endpoint(request: PerguntaRequest):
    """
    Recebe uma pergunta JSON e retorna a resposta do assistente.
    """
    if not motor_rag:
        raise HTTPException(status_code=500, detail="Motor RAG não foi inicializado.")
    
    # Chama a lógica do arquivo rag_engine.py
    resultado = motor_rag.gerar_resposta(request.texto, history=request.history)
    
    if not resultado["sucesso"]:
        status = resultado.get("status")
        if status == 429:
            retry = resultado.get("retry_after") or ""
            valid_retry = retry.isascii() and retry.isdigit() and len(retry) <= 4 and 0 < int(retry) <= 3600
            headers = {"Retry-After": retry} if valid_retry else None
            raise HTTPException(status_code=429, detail="O chatbot está ocupado.", headers=headers)
        if status == 504:
            raise HTTPException(status_code=504, detail="O chatbot demorou para responder.")
        raise HTTPException(status_code=502, detail="O serviço de chat não conseguiu responder.")
    
    return {
        "resposta": resultado["resposta"],
        "fontes": resultado["fontes"]
    }

@app.get("/")
async def root():
    return {"status": "online", "message": "API de Apicultura rodando! Acesse /docs para testar."}