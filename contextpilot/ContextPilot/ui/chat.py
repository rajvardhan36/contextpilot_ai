"""Chat interface with memory + RAG + tool routing."""
import streamlit as st
from core.assistant import ask
from database import sqlite_db as db
from config import DEFAULT_MODEL


def render():
    st.header("💬 Chat with ContextPilot")

    models = db.get_setting("model", DEFAULT_MODEL)
    use_rag = db.get_setting("use_rag", "1") == "1"

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": r["role"], "content": r["content"]} for r in db.get_chat_history(30)
        ]

    for m in st.session_state.messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    user_msg = st.chat_input("Ask about your documents, tasks, or meetings…")
    if user_msg:
        st.session_state.messages.append({"role": "user", "content": user_msg})
        with st.chat_message("user"):
            st.markdown(user_msg)
        with st.chat_message("assistant"):
            with st.spinner("Thinking locally…"):
                reply = ask(user_msg, model=models,
                            history=st.session_state.messages[:-1], use_rag=use_rag)
            st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("🗑️ Clear chat"):
            db.clear_chat()
            st.session_state.messages = []
            st.rerun()