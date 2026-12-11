"""System control center: model, Ollama status, memory, settings."""
import streamlit as st
from core import ollama_client
from database import sqlite_db as db, vector_store
from modules import memory
from config import DEFAULT_MODEL, DATA_DIR
import shutil


def _dir_size(path):
    total = 0
    for p in path.rglob("*"):
        if p.is_file():
            total += p.stat().st_size
    return total


def render():
    st.header("⚙️ System Control Center")

    st.subheader("Ollama status")
    alive = ollama_client.is_available()
    if alive:
        st.success("✅ Ollama is running")
    else:
        st.error("❌ Ollama is not reachable. Start it with `ollama serve`.")

    models = ollama_client.list_models()
    st.write("Available models:", ", ".join(models) if models else "(none)")

    current = db.get_setting("model", DEFAULT_MODEL)
    if models:
        idx = models.index(current) if current in models else 0
        chosen = st.selectbox("Active model", models, index=idx)
        if chosen != current:
            db.set_setting("model", chosen)
            st.success(f"Model set to {chosen}")

    st.divider()
    st.subheader("Retrieval settings")
    use_rag = db.get_setting("use_rag", "1") == "1"
    new_rag = st.toggle("Enable RAG (document search) in chat", value=use_rag)
    if new_rag != use_rag:
        db.set_setting("use_rag", "1" if new_rag else "0")

    st.divider()
    st.subheader("🧠 Intelligent memory")
    with st.form("mem"):
        k = st.text_input("Key")
        v = st.text_input("Value")
        if st.form_submit_button("Remember") and k and v:
            memory.remember(k, v)
            st.success("Saved")
            st.rerun()
    for m in memory.all_memory():
        c1, c2 = st.columns([5, 1])
        c1.write(f"**{m['key']}** → {m['value']}")
        if c2.button("Forget", key=f"forget_{m['id']}"):
            memory.forget(m["id"])
            st.rerun()

    st.divider()
    st.subheader("Storage")
    size_mb = _dir_size(DATA_DIR) / (1024 * 1024)
    st.write(f"Data folder: `{DATA_DIR}` — {size_mb:.2f} MB")
    st.write(f"Vector store chunks: {vector_store.count()}")
    st.write(f"Indexed sources: {len(vector_store.list_sources())}")