"""Landing dashboard with quick stats."""
import streamlit as st
from modules import work_manager, knowledge, memory
from database import vector_store
from core import ollama_client


def render():
    st.markdown(
        """
        <div style="
            background: linear-gradient(120deg, #101b31 0%, #142d50 100%);
            border: 1px solid #284b75;
            border-radius: 16px;
            padding: 1.5rem 1.75rem;
            margin-bottom: 1.5rem;
        ">
            <div style="color: #70b7ff; font-size: 0.78rem; font-weight: 700;
                        letter-spacing: 0.12em; text-transform: uppercase;">
                Your personal workspace
            </div>
            <h1 style="margin: 0.35rem 0 0.25rem; color: #f3f7ff;">
                ContextPilot AI
            </h1>
            <p style="margin: 0; color: #b7c8df;">
                Your work, information, and intelligent assistant in one place.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    pending = len(work_manager.get_tasks("Pending"))
    completed = len(work_manager.get_tasks("Completed"))
    with c1.container(border=True):
        st.metric("Pending tasks", pending)
    with c2.container(border=True):
        st.metric("Completed", completed)
    with c3.container(border=True):
        st.metric("Documents", len(knowledge.sources()))
    with c4.container(border=True):
        st.metric("Chunks", vector_store.count())

    st.divider()
    st.subheader("Status")
    if ollama_client.is_available():
        st.success("Ollama online — local AI ready")
    else:
        st.warning("Ollama offline. Run `ollama serve` to enable the assistant.")

    st.subheader("Highest priority task")
    st.info(work_manager.highest_priority())

    st.subheader("Recent memory")
    mem = memory.all_memory()[:5]
    if mem:
        for m in mem:
            st.write(f"• **{m['key']}**: {m['value']}")
    else:
        st.caption("No saved memory yet.")