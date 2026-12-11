"""Knowledge base: upload, index, and retrieve documents."""
import uuid
from pathlib import Path
from config import DOCS_DIR, TOP_K
from modules.document_processor import process_file
from database import vector_store


def save_and_index(uploaded_file) -> dict:
    """Uploaded file from Streamlit has .name and .read()."""
    name = uploaded_file.name
    safe_name = name.replace(" ", "_")
    dest = DOCS_DIR / safe_name
    with open(dest, "wb") as f:
        f.write(uploaded_file.read())

    try:
        raw, chunks = process_file(dest)
    except Exception as e:
        return {"ok": False, "error": str(e), "filename": safe_name}

    doc_id = uuid.uuid4().hex[:12]
    n = vector_store.add_chunks(doc_id, safe_name, chunks)
    return {"ok": True, "filename": safe_name, "chunks": n, "chars": len(raw)}


def search(query: str, k: int = TOP_K) -> list[dict]:
    return vector_store.search(query, k=k)


def build_context(results: list[dict]) -> str:
    if not results:
        return ""
    blocks = []
    for i, r in enumerate(results, 1):
        src = r["meta"].get("filename", "document")
        blocks.append(f"[Source {i}: {src}]\n{r['text']}")
    return "\n\n".join(blocks)


def sources() -> list[str]:
    return vector_store.list_sources()