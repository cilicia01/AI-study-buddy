import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
from pypdf import PdfReader

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Study Buddy", layout="wide")

# ------------------ LOAD API KEY ------------------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY not found.")
    st.stop()

client = genai.Client(api_key=api_key)

# ------------------ PDF TEXT EXTRACTOR ------------------
def extract_text_from_pdf(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

# ------------------ GEMINI FUNCTION ------------------
def generate_response(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error: {e}"

# ------------------ HERO SECTION ------------------

st.markdown("""
<div style="text-align:center; padding: 30px 10px;">
    <h1 style="font-size:50px; margin-bottom:10px;">
        📚 AI Study Buddy
    </h1>
    <h3 style="color:#4CAF50; margin-top:0;">
        👋 Hey there!
    </h3>
    <p style="font-size:18px; max-width:750px; margin:auto; line-height:1.6;">
        I'm your <b>AI Study Buddy</b> 📖<br><br>
I'll be your study companion throughout your learning journey —
helping you break down complex topics,
revise efficiently, and test your understanding.<br><br>
        <span style="color:#FF6B6B; font-weight:bold;">
            Let’s ace this together! 💪✨
        </span>
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ------------------ SIDEBAR INPUT ------------------

st.sidebar.title("📂 Input Options")

input_option = st.sidebar.radio(
    "Choose Input Type:",
    ["Enter Topic", "Paste Study Text", "Upload PDF"]
)

study_content = ""

# 🔹 OPTION 1: Topic
if input_option == "Enter Topic":
    study_content = st.sidebar.text_input("Enter topic:")

# 🔹 OPTION 2: Paste Text
elif input_option == "Paste Study Text":
    study_content = st.sidebar.text_area("Paste your study material:", height=200)

# 🔹 OPTION 3: Upload PDF
elif input_option == "Upload PDF":
    uploaded_file = st.sidebar.file_uploader("Upload your PDF", type=["pdf"])
    if uploaded_file is not None:
        study_content = extract_text_from_pdf(uploaded_file)
        st.sidebar.success("PDF uploaded and text extracted successfully!")

# ------------------ STUDY TOOLS ------------------

if study_content:

    st.subheader("📚 Study Tools")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["📘 Summary", "🧠 Flashcards", "❓ Quiz", "💬 Ask Questions"]
    )

    with tab1:
        if st.button("Generate Summary"):
            with st.spinner("Generating summary..."):
                prompt = f"Summarize this clearly and simply:\n{study_content}"
                st.markdown(generate_response(prompt))

    with tab2:
        if st.button("Generate Flashcards"):
            with st.spinner("Generating flashcards..."):
                prompt = f"Create flashcards in Q&A format from this:\n{study_content}"
                st.markdown(generate_response(prompt))

    with tab3:
        if st.button("Generate Quiz"):
            with st.spinner("Generating quiz..."):
                prompt = f"Generate 5 multiple choice questions with answers from this:\n{study_content}"
                st.markdown(generate_response(prompt))

    with tab4:
        user_question = st.text_input("Ask a question about the material:")
        if st.button("Get Answer"):
            with st.spinner("Thinking..."):
                prompt = f"""
Based on this material:
{study_content}

Answer this question:
{user_question}
"""
                st.markdown(generate_response(prompt))