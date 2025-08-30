import streamlit as st
import requests

st.set_page_config(page_title="AI Microservices UI", layout="wide")
st.title("AI Microservices Demo")

BASE_URL = "http://127.0.0.1:8000"

# --- Text Summarization ---
st.header("1️⃣ Text Summarization")
user_text = st.text_area("Enter text to summarize:", height=150)
summary_style = st.radio("Summary style:", ["short", "detailed"])
uploaded_file = st.file_uploader("Or upload a file", type=["pdf", "txt", "docx"])

if st.button("Summarize"):
    if uploaded_file:
        response = requests.post(f"{BASE_URL}/summarizer/summarize/file", files={"file": uploaded_file}, params={"style": summary_style})
    else:
        response = requests.post(f"{BASE_URL}/summarizer/summarize", json={"text": user_text, "style": summary_style})
    if response.status_code == 200:
        st.session_state.summary = response.json().get("summary")

if "summary" in st.session_state:
    st.subheader("Summary")
    st.write(st.session_state.summary)

st.markdown("---")

# --- Q&A over Documents ---
st.header("2️⃣ Q&A over Documents")
context = st.text_area("Enter document/context:", height=150)
uploaded_qa_file = st.file_uploader("Or upload a file for Q&A", type=["pdf", "txt", "docx"], key="qa_file")
question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if uploaded_qa_file:
        response = requests.post(f"{BASE_URL}/qa/qa/file", files={"file": uploaded_qa_file}, params={"question": question})
    else:
        response = requests.post(f"{BASE_URL}/qa/qa", json={"context": context, "question": question})
    if response.status_code == 200:
        st.session_state.answer = response.json().get("answer")

if "answer" in st.session_state:
    st.subheader("Answer")
    st.write(st.session_state.answer)

st.markdown("---")

# --- Dynamic Learning Path Suggestion ---
st.header("3️⃣ Dynamic Learning Path")
goal = st.text_input("Enter your learning goal/topic:")
level = st.selectbox("Your current level:", ["beginner", "intermediate", "advanced"])

if st.button("Suggest Learning Path"):
    response = requests.post(f"{BASE_URL}/learning-path/learning-path", json={"goal": goal})
    if response.status_code == 200:
        st.session_state.learning_path = response.json().get("learning_path")

if "learning_path" in st.session_state:
    st.subheader("Suggested Learning Path")
    st.write(st.session_state.learning_path)
