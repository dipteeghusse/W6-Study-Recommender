"""
Streamlit UI — MITAOE Personalized Study Recommender (W6)
Powered by: LangGraph · LangChain · MCP · Groq llama-3.3-70b-versatile (free)
"""
import os
import uuid
import json

import streamlit as st

from agent import generate_study_plan, follow_up

# ─── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MITAOE Study Recommender",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image(
        "https://mitaoe.ac.in/images/mit-logo.png",
        width=180,
    )
    st.title("Study Recommender")
    st.caption("CSE (AI & ML) · MITAOE")

    st.divider()

    st.subheader("Configuration")
    api_key_input = st.text_input(
        "Groq API Key",
        type="password",
        placeholder="gsk_...",
        help="Free key at console.groq.com — Required if GROQ_API_KEY env var is not set.",
    )
    api_key = api_key_input or os.getenv("GROQ_API_KEY", "")

    st.divider()
    st.subheader("About")
    st.markdown(
        """
        This tool generates a **7-day personalized study plan** based on your
        weak subjects and recent marks.

        **Powered by**
        - 🦜 LangChain + LangGraph
        - 🔌 MCP (Model Context Protocol) tools
        - ⚡ Groq llama-3.3-70b-versatile (free)
        - 🎈 Streamlit

        Resources sourced from NPTEL, YouTube, GeeksForGeeks, and Papers with Code.
        """
    )

    st.divider()
    if st.button("Clear Session", use_container_width=True):
        for key in ["session_id", "plan_generated", "plan_output", "chat_history", "marks_rows"]:
            st.session_state.pop(key, None)
        st.rerun()

# ─── Session state defaults ───────────────────────────────────────────────────
if "session_id" not in st.session_state:
    st.session_state.session_id = "student_" + str(uuid.uuid4())[:8]
if "plan_generated" not in st.session_state:
    st.session_state.plan_generated = False
if "plan_output" not in st.session_state:
    st.session_state.plan_output = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "marks_rows" not in st.session_state:
    st.session_state.marks_rows = [{"subject": "", "marks": ""}]

# ─── Header ───────────────────────────────────────────────────────────────────
st.title("📚 Personalized Study Recommender")
st.markdown(
    "Enter your details below to receive a **free-resource backed 7-day study plan** "
    "tailored to your weak subjects."
)
st.caption(f"Session ID: `{st.session_state.session_id}`")

st.divider()

# ─── Input form ───────────────────────────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("Student Information")
    student_name = st.text_input("Full Name *", placeholder="e.g. Aarav Sharma")
    student_id = st.text_input("Student ID", placeholder="e.g. MITAOE2024001")

    weak_subjects = st.text_area(
        "Weak Subjects *",
        placeholder="e.g. Machine Learning, Deep Learning, Statistics",
        height=100,
        help="List all subjects you want the plan to focus on.",
    )

with col2:
    st.subheader("Recent Marks / Scores")
    st.caption("Add one row per subject (leave blank to skip).")

    for i, row in enumerate(st.session_state.marks_rows):
        c1, c2, c3 = st.columns([3, 2, 1])
        with c1:
            st.session_state.marks_rows[i]["subject"] = st.text_input(
                "Subject", value=row["subject"], key=f"sub_{i}", label_visibility="collapsed",
                placeholder=f"Subject {i+1}"
            )
        with c2:
            st.session_state.marks_rows[i]["marks"] = st.text_input(
                "Marks", value=row["marks"], key=f"mrk_{i}", label_visibility="collapsed",
                placeholder="Score (e.g. 45/100)"
            )
        with c3:
            if st.button("✕", key=f"del_{i}") and len(st.session_state.marks_rows) > 1:
                st.session_state.marks_rows.pop(i)
                st.rerun()

    if st.button("+ Add Subject", use_container_width=True):
        st.session_state.marks_rows.append({"subject": "", "marks": ""})
        st.rerun()

st.divider()

# ─── Generate button ──────────────────────────────────────────────────────────
generate_clicked = st.button(
    "Generate My Study Plan",
    type="primary",
    use_container_width=True,
    disabled=not (student_name.strip() and weak_subjects.strip() and api_key),
)

if not api_key:
    st.warning("Please enter your Groq API key in the sidebar (free at console.groq.com).")

if generate_clicked:
    marks_dict = {
        row["subject"]: row["marks"]
        for row in st.session_state.marks_rows
        if row["subject"].strip()
    }

    if student_id.strip():
        st.session_state.session_id = student_id.strip()

    with st.spinner("Generating your personalized 7-day study plan…"):
        try:
            plan = generate_study_plan(
                student_name=student_name.strip(),
                weak_subjects=weak_subjects.strip(),
                marks=marks_dict,
                session_id=st.session_state.session_id,
                api_key=api_key,
            )
            st.session_state.plan_output = plan
            st.session_state.plan_generated = True
            st.session_state.chat_history = []
        except Exception as e:
            st.error(f"Error generating plan: {e}")

# ─── Study Plan output ────────────────────────────────────────────────────────
if st.session_state.plan_generated and st.session_state.plan_output:
    st.divider()
    st.subheader("Your 7-Day Study Plan")
    st.markdown(st.session_state.plan_output)

    col_a, col_b = st.columns(2)
    with col_a:
        st.download_button(
            label="Download as Markdown",
            data=st.session_state.plan_output,
            file_name=f"study_plan_{st.session_state.session_id}.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with col_b:
        if st.button("Regenerate Plan", use_container_width=True):
            st.session_state.plan_generated = False
            st.session_state.plan_output = ""
            st.rerun()

    # ─── Follow-up chat ───────────────────────────────────────────────────────
    st.divider()
    st.subheader("Ask a Follow-up Question")
    st.caption("Ask for more details, alternative resources, or adjustments to your plan.")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("e.g. Can you suggest more YouTube videos for Day 3?"):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking…"):
                try:
                    reply = follow_up(
                        message=prompt,
                        session_id=st.session_state.session_id,
                        api_key=api_key,
                    )
                    st.markdown(reply)
                    st.session_state.chat_history.append({"role": "assistant", "content": reply})
                except Exception as e:
                    err = f"Error: {e}"
                    st.error(err)
                    st.session_state.chat_history.append({"role": "assistant", "content": err})
