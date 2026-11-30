
"""PDF ingestion and ChromaDB management.

Workflow: uploaded PDF bytes -> validation -> local file -> PDF text extraction
-> text chunks -> Ollama embeddings -> persistent ChromaDB collection.
This module is stored in the Scripts folder and uses the parent project
directory for the data and ChromaDB folders.
"""

from pathlib import Path
import hashlib
import re

# Import PDF loading, text splitting, embeddings and vector database tools
# pyrefly: ignore[missing-import]
from langchain_community.document_loaders import PyMuPDFLoader
# pyrefly: ignore[missing-import]
from langchain_text_splitters import RecursiveCharacterTextSplitter
# pyrefly: ignore[missing-import]
from langchain_ollama import OllamaEmbeddings
# pyrefly: ignore[missing-import]
from langchain_chroma import Chroma


# Define project directories and ChromaDB collection
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "chroma_db"
COLLECTION = "university_knowledge"

# Create the data folder if it does not exist
DATA_DIR.mkdir(parents=True, exist_ok=True)


# Initialize the persistent ChromaDB vector store
def get_vectorstore():
    # Load the Ollama embedding model
    embeddings = OllamaEmbeddings(
        model="qwen3-embedding:0.6b"
    )

    # Connect to the university knowledge collection
    return Chroma(
        collection_name=COLLECTION,
        embedding_function=embeddings,
        persist_directory=str(DB_PATH)
    )


# Process and index an uploaded PDF document
def ingest_pdf(uploaded_file):
    """Save and index a PDF uploaded through Streamlit."""

    # Read the uploaded PDF content
    pdf_bytes = uploaded_file.getvalue()

    # Validate the uploaded file format
    if not pdf_bytes.startswith(b"%PDF-"):
        raise ValueError("The uploaded file is not a valid PDF.")

    # Generate a unique hash to identify the document
    file_hash = hashlib.sha256(pdf_bytes).hexdigest()

    # Clean the original filename
    filename = Path(uploaded_file.name).name
    filename = re.sub(r"[^a-zA-Z0-9._-]", "_", filename)

    # Generate a unique filename to avoid overwriting other PDFs
    saved_name = f"{file_hash[:12]}_{filename}"
    pdf_path = DATA_DIR / saved_name

    # Connect to the vector database
    vectorstore = get_vectorstore()

    # Check whether the PDF has already been indexed
    existing = vectorstore.get(
        where={"file_hash": file_hash},
        limit=1
    )

    if existing["ids"]:
        return f"Already indexed: {filename}"

    # Save the uploaded PDF to the data folder
    pdf_path.write_bytes(pdf_bytes)

    try:
        # Load and extract text from the PDF
        loader = PyMuPDFLoader(str(pdf_path))
        documents = loader.load()

        # Split extracted text into smaller chunks
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=150
        )

        chunks = splitter.split_documents(documents)

        # Check whether any text was extracted
        if not chunks:
            raise ValueError("No extractable text found in PDF.")

        # Attach document identification details to every chunk
        for chunk in chunks:
            chunk.metadata["file_hash"] = file_hash
            chunk.metadata["filename"] = filename
            chunk.metadata["source"] = saved_name

        # Generate stable IDs for the document chunks
        chunk_ids = [
            f"{file_hash}_{i}"
            for i in range(len(chunks))
        ]

        # Generate embeddings and store the chunks in ChromaDB
        vectorstore.add_documents(
            documents=chunks,
            ids=chunk_ids
        )

        # Return the indexing result
        return (
            f"Successfully indexed {filename} "
            f"({len(chunks)} chunks)"
        )

    except Exception:
        # Remove any partially indexed chunks if processing fails
        partial = vectorstore.get(
            where={"file_hash": file_hash}
        )
        if partial["ids"]:
            vectorstore.delete(ids=partial["ids"])

        # Remove the saved PDF if ingestion fails
        pdf_path.unlink(missing_ok=True)
        raise


# Retrieve the list of stored PDF documents
def list_documents():
    """Return the PDFs stored in the data folder."""

    return sorted(DATA_DIR.glob("*.pdf"))
