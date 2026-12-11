"""Extract text from PDF/DOCX/TXT and split into chunks."""
import pymupdf as fitz
import docx
from pathlib import Path
from config import CHUNK_SIZE, CHUNK_OVERLAP


def extract_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        text_parts = []
        with fitz.open(path) as doc:
            for page in doc:
                text_parts.append(page.get_text())
        return "\n".join(text_parts)
    if suffix == ".docx":
        d = docx.Document(path)
        return "\n".join(p.text for p in d.paragraphs)
    if suffix in (".txt", ".md"):
        return path.read_text(encoding="utf-8", errors="ignore")
    raise ValueError(f"Unsupported file type: {suffix}")


def chunk_text(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    text = " ".join(text.split())
    if not text:
        return []
    chunks, start = [], 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start = end - overlap
        if start < 0:
            start = 0
        if end >= len(text):
            break
    return [c.strip() for c in chunks if c.strip()]


def process_file(path: Path) -> tuple[str, list[str]]:
    raw = extract_text(path)
    return raw, chunk_text(raw)