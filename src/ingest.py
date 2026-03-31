import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")
COLLECTION_NAME = os.getenv("PG_VECTOR_COLLECTION_NAME")
CONNECTION_STRING = os.getenv("DATABASE_URL")
EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL")


def ingest_pdf():
    print("📄 Carregando PDF...")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()
    print(f"   → {len(documents)} página(s) carregada(s)")

    print("✂️  Dividindo em chunks...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
    )
    chunks = splitter.split_documents(documents)
    print(f"   → {len(chunks)} chunk(s) gerado(s)")

    print("🔢 Inicializando modelo de embeddings...")
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)

    print("💾 Salvando vetores no PostgreSQL...")
    PGVector.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        connection=CONNECTION_STRING,
        pre_delete_collection=True,
    )

    print("✅ Ingestão concluída com sucesso!")


if __name__ == "__main__":
    ingest_pdf()