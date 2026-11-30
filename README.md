# Chatbot apícola com LLM e RAG

> Trabalho de Conclusão de Curso (TCC) — Engenharia de Software — Universidade Federal do Ceará (UFC), Campus Quixadá

Este repositório contém o serviço de inteligência artificial do **ColonyBot**, chatbot integrado ao aplicativo móvel **Revise!/Colonymon** para apoiar apicultores com dúvidas técnicas sobre manejo de abelhas, com foco no Semiárido Brasileiro.

O chatbot usa uma arquitetura de **Geração Aumentada por Recuperação (RAG)**. Antes de gerar uma resposta, o sistema pesquisa trechos semanticamente relacionados em uma base formada por manuais técnicos de apicultura. Esses trechos são enviados ao modelo de linguagem como contexto, junto da pergunta e do histórico recente da conversa.

Esta branch registra o serviço Python usado no teste final do ColonyBot no Android em 30/11/2026.

## Visão geral do fluxo

O Revise! envia a pergunta à API ColonyMon. Ela verifica a sessão e encaminha a pergunta e o histórico recente para `POST /chat` neste serviço. O motor combina a busca por palavras com a busca semântica nos manuais. A Groq seleciona as passagens, redige a resposta e confere seu apoio nos trechos. Quando falta apoio, o app exibe um aviso de orientação geral e a lista de fontes fica vazia.

## Funcionalidades atuais

- Recuperação de conteúdo técnico por termos e por similaridade semântica.
- Base vetorial persistida localmente com ChromaDB.
- Embeddings em português com o modelo `ruanchaves/bert-base-portuguese-cased-assin2-similarity`.
- Geração de respostas com o modelo `openai/gpt-oss-120b`, acessado pela Groq.
- Verificação das fontes usadas em respostas documentais.
- Retorno dos nomes dos manuais usados na recuperação.
- Memória conversacional por janela deslizante.
- API REST com documentação automática do FastAPI.
- Scripts de comparação entre RAG e LLM sem RAG e entre diferentes modelos de embedding.
- Avaliação semântica das respostas por BERTScore.

## Memória da conversa

O serviço Python recebe pares no formato `[pergunta, resposta]` e usa os três mais recentes. Quando necessário, o motor usa o histórico para reformular a busca de uma pergunta de continuação. O histórico das conversas salvas pertence à API ColonyMon.

## Tecnologias

- Python 3.9 ou superior.
- FastAPI e Uvicorn.
- LangChain.
- ChromaDB.
- Hugging Face e Sentence Transformers.
- BERT-PT para embeddings.
- Groq Cloud para acesso ao GPT-OSS 120B.
- PyTorch com processamento em CPU.

## Estrutura do repositório

```text
.
├── app/
│   ├── api.py                     # Endpoints e inicialização do FastAPI
│   └── rag_engine.py              # Recuperação, prompt, memória e chamada ao LLM
├── data/
│   ├── manuais_pdf/               # Documentos originais em PDF
│   ├── manuais_md/                # Versões textuais usadas na indexação
│   ├── chroma_db/                 # Base vetorial experimental com MiniLM
│   ├── chroma_db_bert/            # Base vetorial atual com BERT-PT
│   └── ground_truth.json          # Perguntas e respostas de referência
├── scripts/
│   ├── criar_banco.py             # Geração da base experimental
│   ├── criar_banco_bert.py        # Geração da base com BERT-PT
│   ├── test_rag_comparison.py     # Comparação entre RAG e LLM sem RAG
│   ├── test_embedding_comparison.py
│   └── test_bertscore.py          # Avaliação em relação ao ground truth
├── tests/
│   ├── diagnostico_precisao.py    # Inspeção dos documentos recuperados
│   ├── test_memory.py             # Verificação da memória conversacional
│   └── teste_validacao_v2.py      # Validação técnica exploratória
├── bertscore_results.md
├── embedding_comparison_results.md
├── rag_comparison_results.md
├── additional_test_results.md
└── requirements.txt
```

## Base de conhecimento e indexação

Os manuais convertidos para Markdown são lidos da pasta `data/manuais_md`. Cada arquivo é dividido em trechos de 1.000 caracteres, com sobreposição de 200 caracteres. O nome do arquivo é salvo no metadado `fonte` de cada trecho.

### Documentos utilizados no RAG

Atualmente, a base vetorial contém as versões convertidas dos seguintes materiais:

- **Apicultura nordestina: principais mercados, riscos e oportunidades** — `2006_SDET_12.pdf`.
- **A Polinização Agrícola por Insetos no Brasil** — `A Polinização Agrícola por insetos no Brazil.pdf`.
- **Criação de Abelhas (Apicultura), 2ª edição revista e atualizada** — `ABCCriacaodeabelhas2edLR2016.pdf`.
- **Biologia das Abelhas** — `Biologia_das_Abelhas.pdf`.
- **Manejo Integrado na Apicultura** — `Cartilha-manejo-integrado-EPAGRI.pdf`.
- **Manual da Apicultura** — `Manual da Apicultura.pdf`.
- **Apicultura Integrada e Sustentável** — `SEBRAE-Apicultura-Integrada-e-Sustentavel.pdf`.
- **Guia de Plantas Visitadas por Abelhas na Caatinga** — `livro_203_Guia_Plantas_Caatinga.pdf`.

Os arquivos originais estão em `data/manuais_pdf`, e as versões em Markdown efetivamente usadas na indexação estão em `data/manuais_md`.

O índice já incluído em `data/chroma_db_bert` usa a coleção `langchain`. O serviço validado usa `apicultura_db`. Na conferência desta entrega, as duas coleções continham os mesmos 1.721 pares de texto e fonte dos oito manuais. Os identificadores internos e os arquivos dos índices podem diferir.

Para reconstruir o índice, execute `python scripts/criar_banco_bert.py` em uma cópia com a pasta de saída vazia. O script cria a coleção `apicultura_db`. Para usar a base já incluída, siga a configuração abaixo.

## Instalação local

### Pré-requisitos

- Python 3.9 ou superior.
- Uma chave válida da Groq.
- Memória e espaço suficientes para carregar o modelo de embedding em CPU.

Clone o repositório:

```bash
git clone --branch entrega/colonybot-validado-2026-11-30 https://github.com/bruno2703/Chatbot-com-Inteligencia-Artificial.git
cd Chatbot-com-Inteligencia-Artificial
```

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

No Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz:

```env
GROQ_API_KEY=sua_chave_da_groq
GROQ_MODEL=openai/gpt-oss-120b
CHROMA_COLLECTION=langchain
```

Para o índice reconstruído ou o da instalação validada, use `CHROMA_COLLECTION=apicultura_db`. Guarde a chave da sua conta fora do Git.

## Execução

Para desenvolvimento local:

```bash
uvicorn app.api:app --reload
```

A API ficará disponível por padrão em `http://127.0.0.1:8000`. A documentação interativa estará em `http://127.0.0.1:8000/docs`.

Para disponibilizar o serviço na rede da máquina virtual:

```bash
uvicorn app.api:app --host 0.0.0.0 --port 8000
```

O modo definitivo de inicialização da VM — por exemplo, serviço do sistema, contêiner ou proxy reverso — não está configurado neste repositório. Além de atualizar este código, a implantação deve manter a variável `GROQ_API_KEY`, o banco vetorial e o endereço consumido pelo aplicativo móvel.

## API

### `GET /`

Verifica se a aplicação FastAPI está respondendo.

Exemplo de resposta:

```json
{
  "status": "online",
  "message": "API de Apicultura rodando! Acesse /docs para testar."
}
```

Esse endpoint confirma a disponibilidade da API, mas não garante isoladamente que o modelo e a base vetorial tenham sido inicializados corretamente.

### `POST /chat`

Recebe a pergunta e, opcionalmente, o histórico recente.

Exemplo de requisição:

```json
{
  "texto": "Como combater a traça da cera?",
  "history": [
    [
      "O que é própolis?",
      "Própolis é uma substância resinosa coletada e processada pelas abelhas."
    ]
  ]
}
```

Exemplo de resposta:

```json
{
  "resposta": "Resposta produzida pelo assistente com base nos trechos recuperados.",
  "fontes": [
    "manual_apicultura.md",
    "SEBRAE-Apicultura-Integrada-e-Sustentavel.md"
  ]
}
```

O serviço informa HTTP 429 quando há limite de uso, 504 quando a geração expira e 502 para outras falhas do provedor ou do processamento. Quando a Groq fornece uma espera válida, a resposta 429 inclui `Retry-After`.

## Integração com o aplicativo móvel

Na versão testada do Revise!, a API ColonyMon recebe a sessão do usuário, chama o serviço Python e devolve a resposta ao aplicativo. A tela do ColonyBot apresenta os manuais citados quando o serviço retorna fontes.

## Avaliação e resultados

O repositório contém três tipos principais de avaliação:

- `rag_comparison_results.md`: testes comparando respostas com RAG e respostas do LLM sem recuperação. Os resultados demonstraram que o uso do RAG reduziu drasticamente as alucinações, especialmente em perguntas sobre plantas do Semiárido e recomendações técnicas, como dosagens de medicamentos.
- `embedding_comparison_results.md`: testes comparativos entre o MiniLM multilíngue e o BERT-PT. O BERT-PT apresentou recuperação de contexto 30% mais precisa para termos técnicos em português.
- `bertscore_results.md`: comparação semântica entre as respostas do sistema e seis respostas de referência, com F1 médio registrado de `0,6685`.
- `additional_test_results.md`: registro de dez perguntas adicionais enviadas diretamente à versão publicada do chatbot, com as respostas e fontes retornadas pela API.

Esses resultados históricos se referem à configuração com RAG, embeddings BERT-PT e Llama 3.3 70B. A entrega desta branch usa o GPT-OSS 120B. O BERTScore complementa os testes comparativos medindo a proximidade semântica das respostas em relação ao gabarito técnico. Como todo sistema baseado em modelo de linguagem, o ColonyBot deve ser utilizado como ferramenta de apoio e não como substituto de assistência técnica profissional.

## Limitações atuais

- A relevância das passagens depende da cobertura dos manuais e da interpretação da situação relatada.
- O serviço Python delega autenticação e persistência do histórico à API ColonyMon usada pelo app.
- A cota da Groq é compartilhada pelas gerações e uma pergunta pode exigir mais de uma chamada.

- A inicialização do modelo pode consumir tempo e memória consideráveis na máquina virtual.
- O serviço depende da disponibilidade externa da Groq.

## Autoria

Projeto desenvolvido por **Bruno** como parte do Trabalho de Conclusão de Curso em Engenharia de Software da UFC, Campus Quixadá.

- Orientador: Rafael Braga.
- Instituição: Universidade Federal do Ceará — Campus Quixadá.
