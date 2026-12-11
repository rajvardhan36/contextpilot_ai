"""ContextPilot AI — main Streamlit entry point."""
import streamlit as st
from database.sqlite_db import init_db
from ui import dashboard, chat, knowledge_ui, work_ui, settings
from config import APP_TITLE, APP_TAGLINE, DEFAULT_MODEL
from database import sqlite_db

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_db()

# Sidebar
with st.sidebar:
    st.title("🧭 ContextPilot AI")
    st.caption(APP_TAGLINE)
    page = st.radio(
        "Navigate",
        ["🏠 Dashboard", "💬 Chat", "📚 Knowledge", "✅ Work Manager", "⚙️ Settings"],
    )
    st.divider()
    st.caption(f"Model: `{sqlite_db.get_setting('model', DEFAULT_MODEL)}`")

PAGES = {
    "🏠 Dashboard": dashboard.render,
    "💬 Chat": chat.render,
    "📚 Knowledge": knowledge_ui.render,
    "✅ Work Manager": work_ui.render,
    "⚙️ Settings": settings.render,
}
PAGES[page]()