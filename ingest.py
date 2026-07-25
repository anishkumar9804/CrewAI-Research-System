"""
Ingests documents from DOCS_DIR, splits them into chunks, embeds them
with a local Ollama embedding model, and persists them to a Chroma
vector store on disk.

Run this once (and again any time you add new documents):
    python ingest.py
"""
import os
from langchain_community.document_loaders import (
    DirectoryLoader,
    PyPDFLoader,
    TextLoader,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

import config


def load_documents(docs_dir: str):
    docs = []

    pdf_loader = DirectoryLoader(
        docs_dir, glob="**/*.pdf", loader_cls=PyPDFLoader, show_progress=True
    )
    docs.extend(pdf_loader.load())

    txt_loader = DirectoryLoader(
        docs_dir, glob="**/*.txt", loader_cls=TextLoader, show_progress=True
    )
    docs.extend(txt_loader.load())

    md_loader = DirectoryLoader(
        docs_dir, glob="**/*.md", loader_cls=TextLoader, show_progress=True
    )
    docs.extend(md_loader.load())

    return docs


def build_vectorstore():
    if not os.path.isdir(config.DOCS_DIR) or not os.listdir(config.DOCS_DIR):
        raise FileNotFoundError(
            f"No documents found in '{config.DOCS_DIR}'. "
            f"Add some .pdf / .txt / .md files there first."
        )

    print(f"Loading documents from {config.DOCS_DIR} ...")
    raw_docs = load_documents(config.DOCS_DIR)
    print(f"Loaded {len(raw_docs)} raw documents.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800, chunk_overlap=120
    )
    chunks = splitter.split_documents(raw_docs)
    print(f"Split into {len(chunks)} chunks.")

    embeddings = OllamaEmbeddings(
        model=config.OLLAMA_EMBED_MODEL, base_url=config.OLLAMA_BASE_URL
    )

    print("Embedding + persisting to Chroma (this may take a bit)...")
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=config.VECTORSTORE_DIR,
    )
    print(f"Done. Vector store saved to '{config.VECTORSTORE_DIR}'.")


if __name__ == "__main__":
    build_vectorstore()