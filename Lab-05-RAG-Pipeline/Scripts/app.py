
"""Streamlit interface for the University AI Assistant.

This module handles PDF uploads, displays stored documents, and provides the
chat interface. Document processing is delegated to ingest.py, while question
retrieval and answer generation are delegated to rag_pipeline.py.
"""

import streamlit as st

# Import document processing and RAG pipeline functions
from ingest import ingest_pdf, list_documents
from rag_pipeline import ask_university


# Main page configuration
st.set_page_config(
    page_title="University AI Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 University AI Assistant")
st.caption("Document-based University Knowledge System")


# Sidebar document management
with st.sidebar:
    st.header("📚 Knowledge Base")

    # Accept university PDF documents
    uploaded_files = st.file_uploader(
        "Upload university PDF documents",
        type=["pdf"],
        accept_multiple_files=True
    )

    # Process uploaded documents
    if st.button("Process Documents", type="primary"):
        if uploaded_files:
            progress = st.progress(0)

            # Process each uploaded PDF
            for i, uploaded_file in enumerate(uploaded_files):
                try:
                    with st.spinner(
                        f"Processing {uploaded_file.name}..."
                    ):
                        message = ingest_pdf(uploaded_file)
                    st.success(message)

                except Exception as e:
                    st.error(
                        f"Failed: {uploaded_file.name} - {e}"
                    )

                # Update document processing progress
                progress.progress(
                    (i + 1) / len(uploaded_files)
                )
        else:
            st.warning("Please select PDF files first.")

    st.divider()
    st.subheader("Stored Documents")

    # Display stored PDF documents
    documents = list_documents()

    if documents:
        st.write(f"PDF files: {len(documents)}")
        for doc in documents:
            st.write(f"📄 {doc.name}")
    else:
        st.info("No PDFs stored yet.")


# Main chat interface
st.header("💬 Ask the University Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversation messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        # Display retrieved sources when available
        if message.get("sources"):
            with st.expander("View Retrieved Sources"):
                for i, source in enumerate(
                    message["sources"], start=1
                ):
                    st.write(
                        f"[Source {i}] "
                        f"{source['document']} "
                        f"— Page {source['page']}"
                    )

# Accept a new question from the user
question = st.chat_input(
    "Ask a question about the university..."
)

# Process the user's question
if question:
    # Add the user question to chat history
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Generate an answer using the RAG pipeline
    with st.chat_message("assistant"):
        with st.spinner("Searching university documents..."):
            try:
                result = ask_university(question)

                # Display the generated answer
                st.markdown(result["answer"])

                # Display retrieved document sources
                if result["sources"]:
                    with st.expander("View Retrieved Sources"):
                        for i, source in enumerate(
                            result["sources"], start=1
                        ):
                            st.write(
                                f"[Source {i}] "
                                f"{source['document']} "
                                f"— Page {source['page']}"
                            )

                # Save the assistant response to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result["sources"]
                })

            except Exception as e:
                st.error(f"Error: {e}")
