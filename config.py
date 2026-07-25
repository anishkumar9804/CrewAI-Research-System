"""
Central configuration for the Multi-Agent Research Assistant.
All settings are pulled from environment variables (see .env.example)
so the project stays fully local / API-key-free when using Ollama.
"""
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
OLLAMA_EMBED_MODEL = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")

DOCS_DIR = os.getenv("DOCS_DIR", "data/sample_docs")
VECTORSTORE_DIR = os.getenv("VECTORSTORE_DIR", "vectorstore")
RAG_TOP_K = int(os.getenv("RAG_TOP_K", "4"))
