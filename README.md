# 🤖 Desafio MBA — Engenharia de Software com IA | Full Cycle

Sistema de busca semântica sobre documentos PDF utilizando **LangChain**, **pgVector** e **OpenAI/Gemini**.
Permite fazer perguntas em linguagem natural e receber respostas baseadas exclusivamente no conteúdo do documento.

---

## 🧠 Como funciona
```
PDF → Chunks → Embeddings → PostgreSQL (pgVector)
                                    ↑
Pergunta → Embedding → Busca Semântica → LLM → Resposta
```

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|---|---|
| Python | Linguagem principal |
| LangChain | Orquestração do pipeline |
| PostgreSQL + pgVector | Armazenamento dos vetores |
| Docker | Execução do banco de dados |
| OpenAI / Gemini | Embeddings e geração de resposta |

---

## 📁 Estrutura do Projeto
```
├── docker-compose.yml     # Banco de dados PostgreSQL + pgVector
├── requirements.txt       # Dependências Python
├── .env.example           # Template de variáveis de ambiente
├── document.pdf           # PDF a ser indexado
└── src/
    ├── ingest.py          # Lê o PDF, gera embeddings e salva no banco
    ├── search.py          # Busca semântica + montagem do prompt
    └── chat.py            # Interface CLI para o usuário
```

---

## 🚀 Como executar

### Pré-requisitos

- Python 3.10+
- Docker e Docker Compose
- Chave de API da [OpenAI](https://platform.openai.com) ou [Gemini](https://aistudio.google.com)

---

### 1. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/seu-repo.git
cd seu-repo
```

### 2. Criar e ativar o ambiente virtual
```bash
python3 -m venv venv
source venv/bin/activate       # Linux/Mac
# venv\Scripts\activate        # Windows
```

### 3. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente
```bash
cp .env.example .env
```

Abra o `.env` e preencha com suas chaves:
```env
GOOGLE_API_KEY=sua-chave-aqui
GOOGLE_EMBEDDING_MODEL=models/embedding-001
OPENAI_API_KEY=sua-chave-aqui
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/rag
PG_VECTOR_COLLECTION_NAME=pdf_documents
PDF_PATH=./document.pdf
```

> 💡 Veja como obter as chaves de API na seção [Obtendo as chaves](#-obtendo-as-chaves-de-api) abaixo.

### 5. Subir o banco de dados
```bash
docker compose up -d
```

Verifique se está rodando:
```bash
docker ps
```

### 6. Adicionar o PDF

Coloque seu documento na raiz do projeto com o nome `document.pdf`.

### 7. Executar a ingestão
```bash
python src/ingest.py
```

> ⚠️ Esse passo só precisa ser executado uma vez, ou sempre que o PDF for alterado.

### 8. Iniciar o chat
```bash
python src/chat.py
```

---

## 💬 Exemplo de uso
```
==================================================
🤖 Chat com PDF — powered by LangChain + pgVector
   Digite 'sair' para encerrar
==================================================

PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: O faturamento da empresa SuperTechIABrazil é de R$ 10.000.000,00.

PERGUNTA: Qual a capital da França?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.

PERGUNTA: sair
Até logo!
```

---

## 🔑 Obtendo as chaves de API

### OpenAI
1. Acesse [platform.openai.com](https://platform.openai.com)
2. Vá em **API Keys → Create new secret key**
3. Dê um nome à chave e clique em **Create**
4. Adicione créditos em **Settings → Billing** (mínimo $5)

### Gemini (possui plano gratuito)
1. Acesse [aistudio.google.com](https://aistudio.google.com)
2. Clique em **Get API Key → Create API Key**
3. Selecione ou crie um projeto Google Cloud

---

## ⚠️ Problemas comuns

| Erro | Causa | Solução |
|---|---|---|
| `connection refused` | Banco não está rodando | `docker compose up -d` |
| `AuthenticationError` | Chave de API inválida | Verificar o `.env` |
| `ModuleNotFoundError` | Dependência faltando | `pip install -r requirements.txt` |
| `collection not found` | Ingestão não foi executada | `python src/ingest.py` |
| Resposta inventada | Temperature alto | Confirmar `temperature=0` no `chat.py` |