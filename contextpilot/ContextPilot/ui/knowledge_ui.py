"""Document upload + search UI."""
import streamlit as st
from modules import knowledge
from database import vector_store


def render():
    st.header("📚 Knowledge Assistant")

    st.subheader("Upload documents")
    files = st.file_uploader(
        "Upload PDF, DOCX or TXT files",
        type=["pdf", "docx", "txt", "md"],
        accept_multiple_files=True,
    )
    if files and st.button("Index documents"):
        for f in files:
            with st.spinner(f"Processing {f.name}…"):
                result = knowledge.save_and_index(f)
            if result["ok"]:
                st.success(f"✅ {result['filename']} → {result['chunks']} chunks indexed")
            else:
                st.error(f"❌ {result['filename']}: {result['error']}")

    st.divider()
    st.subheader("Search your knowledge base")
    q = st.text_input("Semantic search query")
    if q:
        results = knowledge.search(q, k=5)
        if not results:
            st.info("No results. Upload documents first.")
        for r in results:
            src = r["meta"].get("filename", "?")
            with st.expander(f"📄 {src} (chunk {r['meta'].get('chunk', '?')})"):
                st.write(r["text"])

    st.divider()
    st.subheader("Indexed sources")
    srcs = vector_store.list_sources()
    if not srcs:
        st.caption("No documents indexed yet.")
    for s in srcs:
        col1, col2 = st.columns([4, 1])
        col1.write(f"📎 {s}")
        if col2.button("Delete", key=f"del_{s}"):
            vector_store.delete_source(s)
            st.rerun()

    st.caption(f"Total chunks in vector store: {vector_store.count()}")