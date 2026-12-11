"""ChromaDB vector store with sentence-transformers embeddings."""
import chromadb
from chromadb.utils import embedding_functions
from config import CHROMA_DIR, CHROMA_COLLECTION, EMBEDDING_MODEL

_client = None
_collection = None


def _get_collection():
    global _client, _collection
    if _collection is None:
        _client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        emb_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name=EMBEDDING_MODEL
        )
        _collection = _client.get_or_create_collection(
            name=CHROMA_COLLECTION,
            embedding_function=emb_fn,
            metadata={"hnsw:space": "cosine"},
        )
    return _collection


def add_chunks(doc_id: str, filename: str, chunks: list[str]):
    if not chunks:
        return 0
    coll = _get_collection()
    ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
    metadatas = [{"filename": filename, "doc_id": doc_id, "chunk": i} for i in range(len(chunks))]
    coll.add(ids=ids, documents=chunks, metadatas=metadatas)
    return len(chunks)


def search(query: str, k: int = 5):
    coll = _get_collection()
    try:
        res = coll.query(query_texts=[query], n_results=k)
    except Exception:
        return []
    out = []
    docs = res.get("documents", [[]])[0]
    metas = res.get("metadatas", [[]])[0]
    dists = res.get("distances", [[]])[0] if res.get("distances") else [None] * len(docs)
    for doc, meta, dist in zip(docs, metas, dists):
        out.append({"text": doc, "meta": meta, "distance": dist})
    return out


def count():
    try:
        return _get_collection().count()
    except Exception:
        return 0


def list_sources():
    coll = _get_collection()
    try:
        data = coll.get(include=["metadatas"])
        metas = data.get("metadatas", []) or []
        return sorted({m.get("filename", "?") for m in metas if m})
    except Exception:
        return []


def delete_source(filename: str):
    coll = _get_collection()
    try:
        data = coll.get(where={"filename": filename})
        if data["ids"]:
            coll.delete(ids=data["ids"])
    except Exception as e:
        print("delete_source error:", e)