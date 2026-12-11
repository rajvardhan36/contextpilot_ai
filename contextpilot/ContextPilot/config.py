"""Central configuration for ContextPilot AI."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DOCS_DIR = DATA_DIR / "documents"
MEMORY_DIR = DATA_DIR / "memory"
CHROMA_DIR = DATA_DIR / "chroma"
SQLITE_PATH = DATA_DIR / "contextpilot.db"
ASSETS_DIR = BASE_DIR / "assets"

for d in (DATA_DIR, DOCS_DIR, MEMORY_DIR, CHROMA_DIR, ASSETS_DIR):
    d.mkdir(parents=True, exist_ok=True)

# Ollama
OLLAMA_HOST = "http://localhost:11434"
DEFAULT_MODEL = "qwen2.5:1.5b"
FALLBACK_MODELS = ["qwen2.5:1.5b", "qwen2.5:3b", "qwen2:7b", "llama3.1:8b", "mistral:7b"]

# Embeddings
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHROMA_COLLECTION = "contextpilot_docs"

# RAG
CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
TOP_K = 5

# App
APP_TITLE = "ContextPilot AI"
APP_TAGLINE = "Your Work. Your Information. One Intelligent Assistant."
SYSTEM_PROMPT = (
    "You are ContextPilot AI, a private local personal work assistant. "
    "Answer using the provided context when relevant. Be concise, structured, "
    "and helpful. If the context does not contain the answer, say so honestly "
    "and then give your best general answer. Reference sources like [Source: filename]."
)