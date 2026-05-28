import os
import streamlit as st
from dotenv import load_dotenv

from src.reviewer import review_code

load_dotenv()

st.set_page_config(page_title="AI Code Reviewer", layout="wide")
st.title("🔥 AI Code Reviewer")

with st.sidebar:
    st.header("Settings")
    language = st.selectbox(
        "Target language",
        [
            "auto",
            "python",
            "javascript",
            "typescript",
            "java",
            "csharp",
            "go",
            "cpp",
            "c",
            "ruby",
            "php",
        ],
        index=0,
    )

    model = st.text_input("OpenAI model", value="gpt-4o-mini")

api_key_present = bool(os.getenv("OPENAI_API_KEY"))
if not api_key_present:
    st.error("Missing OPENAI_API_KEY. Set it in environment variable or in a .env file.")

code = st.text_area(
    "Input code",
    height=420,
    placeholder="Paste your code here...",
)

if st.button("Review", type="primary", disabled=not api_key_present or not code.strip()):
    with st.spinner("Reviewing..."):
        result = review_code(code=code, language=language if language != "auto" else None, model=model)

    st.subheader("Errors")
    st.write(result.errors_md)

    st.subheader("Improvements")
    st.write(result.improvements_md)

    st.subheader("Best practices")
    st.write(result.best_practices_md)

