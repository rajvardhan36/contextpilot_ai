"""Tasks and notes UI."""
import streamlit as st
from modules import work_manager


def render():
    st.header("✅ Personal Work Manager")

    tab1, tab2, tab3 = st.tabs(["Tasks", "Notes", "Summary"])

    with tab1:
        with st.form("new_task"):
            st.subheader("New task")
            title = st.text_input("Title")
            desc = st.text_area("Description")
            c1, c2 = st.columns(2)
            priority = c1.selectbox("Priority", ["High", "Medium", "Low"], index=1)
            deadline = c2.text_input("Deadline (YYYY-MM-DD)")
            if st.form_submit_button("Add task") and title:
                work_manager.create_task(title, desc, priority, deadline)
                st.success("Task added")
                st.rerun()

        st.subheader("Pending")
        tasks = work_manager.get_tasks("Pending")
        if not tasks:
            st.caption("No pending tasks.")
        for t in tasks:
            with st.container(border=True):
                c1, c2, c3 = st.columns([5, 1, 1])
                c1.markdown(f"**{t['title']}** — `{t['priority']}` — deadline: {t['deadline'] or '—'}")
                if t["description"]:
                    c1.caption(t["description"])
                if c2.button("Done", key=f"done_{t['id']}"):
                    work_manager.set_status(t["id"], "Completed")
                    st.rerun()
                if c3.button("Delete", key=f"del_{t['id']}"):
                    work_manager.remove(t["id"])
                    st.rerun()

        st.subheader("Completed")
        for t in work_manager.get_tasks("Completed"):
            st.markdown(f"~~{t['title']}~~  — `{t['priority']}`")

    with tab2:
        with st.form("new_note"):
            nt = st.text_input("Note title")
            nc = st.text_area("Note content")
            if st.form_submit_button("Save note") and (nt or nc):
                work_manager.create_note(nt, nc)
                st.success("Note saved")
                st.rerun()
        for n in work_manager.get_notes():
            with st.expander(f"🗒️ {n['title'] or '(untitled)'} — {n['created_at'][:10]}"):
                st.write(n["content"])

    with tab3:
        st.text(work_manager.pending_summary())
        st.text(work_manager.highest_priority())