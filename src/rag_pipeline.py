from src.loader import load_pdf
from src.chunker import split_documents
from src.embeddings import create_vector_store
from src.workflow import build_graph
import os

DB_PATH = "chroma_db"
PDF_PATH = "data/knowledge.pdf"


import os

def initialize_db():
    if not os.path.exists("chroma_db"):
        print("Creating vector database...")

        docs = load_pdf(PDF_PATH)
        chunks = split_documents(docs)
        create_vector_store(chunks)

        print("DB created!")
    else:
        print("Using existing DB...")

def run_pipeline(query):
    initialize_db()

    app = build_graph()

    result = app.invoke({"query": query})

    return result["answer"]