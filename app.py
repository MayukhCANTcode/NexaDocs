import streamlit as st
from src.loader import save_uploaded_file
from src.utils import extract_text
from src.embeddings import create_embeddings
from src.chunking import chunk_text
from src.vectorstore import create_faiss_index
from langchain_text_splitters import RecursiveCharacterTextSplitter
# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="DocMind AI",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Header
# -----------------------------
st.title("📄 DocMind AI")
st.caption("Intelligent Document Understanding & Verification System")

st.markdown("---")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("📚 Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "📂 Upload Document",
        "💬 Chat with Document",
        "📋 Verification Report"
    ]
)

# -----------------------------
# Upload Page
# -----------------------------
if page == "📂 Upload Document":

    st.header("Upload Your Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"]
    )

    if uploaded_file:

        file_path = save_uploaded_file(uploaded_file)

        text = extract_text(file_path)

        chunks = chunk_text(text)

        embeddings = create_embeddings(chunks)

        index = create_faiss_index(embeddings)

        st.subheader("Extracted Text")

        st.text_area(
            "Preview",
            text,
            height=300
        )

        st.success("Document uploaded successfully!")

        st.write("Saved at:")

        st.code(file_path)

    st.info("Next Step → Text Extraction")

# -----------------------------
# Chat Page
# -----------------------------
elif page == "💬 Chat with Document":

    st.header("Chat with your document")

    st.warning("No document processed yet.")

# -----------------------------
# Verification Page
# -----------------------------
elif page == "📋 Verification Report":

    st.header("Verification Report")

    st.info("No report generated.")

question = st.text_input("Ask a question")

if question:

    query_embedding = embed_query(question)

    retrieved_chunks = vector_store.search(query_embedding)

    context = "\n\n".join(retrieved_chunks)

    answer = ask_gemini(context, question)

    st.markdown("### 🤖 Answer")

    st.write(answer)
