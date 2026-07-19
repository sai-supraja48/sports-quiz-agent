import streamlit as st
from src.database import load_data
from src.generator import generate_quiz

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="🏏 AI Cricket Quiz Generator",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Load ChromaDB
# -----------------------------
load_data()

# -----------------------------
# Session State
# -----------------------------
if "quiz" not in st.session_state:
    st.session_state.quiz = ""

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.title("🏏 Quiz Settings")

    st.markdown("Generate AI-powered Cricket quizzes using RAG.")

    st.markdown("---")

    difficulty = st.selectbox(
        "🎯 Select Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    st.markdown("---")

    generate = st.button(
        "🚀 Generate Quiz",
        use_container_width=True
    )

    regenerate = st.button(
        "🔄 Regenerate Quiz",
        use_container_width=True
    )

    st.markdown("---")

    st.info(
        """
**Technology Used**

📚 ChromaDB

🌐 DDGS Web Search

🤖 Google Gemini AI
"""
    )

# -----------------------------
# Main Page
# -----------------------------
st.title("🏏 AI-Powered Cricket Quiz Generation Agent")

st.markdown(
"""
Welcome to the **AI-Powered Cricket Quiz Generation Agent**.

This application generates engaging and factually accurate Cricket quizzes using **Retrieval-Augmented Generation (RAG)**.

### Features

- 🏏 Cricket Quiz Generation
- 📚 Historical Cricket Facts (ChromaDB)
- 🌐 Latest Cricket Information (Web Search)
- 🤖 Google Gemini AI
- 🎯 Multiple Difficulty Levels
- 🔄 Regenerate Quiz
"""
)

st.markdown("---")

# -----------------------------
# Generate Quiz
# -----------------------------
if generate:
    with st.spinner("🏏 Generating Cricket Quiz... Please wait..."):
        st.session_state.quiz = generate_quiz(difficulty)

# -----------------------------
# Regenerate Quiz
# -----------------------------
if regenerate:
    with st.spinner("🔄 Generating a New Cricket Quiz..."):
        st.session_state.quiz = generate_quiz(difficulty)

# -----------------------------
# Display Quiz
# -----------------------------
if st.session_state.quiz:

    st.success("✅ Quiz Generated Successfully!")

    st.markdown(
        f"### 🏆 Cricket Quiz ({difficulty} Level)"
    )

    st.markdown("---")

    st.markdown(st.session_state.quiz)

else:

    st.info(
        "👈 Select a difficulty level from the sidebar and click **Generate Quiz**."
    )

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")

st.caption(
    "Developed using Streamlit • ChromaDB • DDGS • Google Gemini AI"
)