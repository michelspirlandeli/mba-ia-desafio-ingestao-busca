import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()

COLLECTION_NAME = os.getenv("PG_VECTOR_COLLECTION_NAME")
CONNECTION_STRING = os.getenv("DATABASE_URL")
EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL")

PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""


def get_vectorstore() -> PGVector:
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    return PGVector(
        embeddings=embeddings,
        collection_name=COLLECTION_NAME,
        connection=CONNECTION_STRING,
    )


def search(question: str, k: int = 10) -> list:
    vectorstore = get_vectorstore()
    return vectorstore.similarity_search_with_score(question, k=k)


def search_prompt(question: str) -> str:
    results = search(question, k=10)
    contexto = "\n\n---\n\n".join([doc.page_content for doc, score in results])
    return PROMPT_TEMPLATE.format(contexto=contexto, pergunta=question)


if __name__ == "__main__":
    pergunta_teste = "Qual o faturamento da empresa?"

    print("=== CHUNKS ENCONTRADOS ===")
    for doc, score in search(pergunta_teste):
        print(f"Score: {score:.4f} | Trecho: {doc.page_content[:80]}...")

    print("\n=== PROMPT MONTADO ===")
    print(search_prompt(pergunta_teste))