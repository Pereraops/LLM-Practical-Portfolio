# Lab 05 – Corrective RAG System Architecture

## 1. Overview

The University Knowledge Assistant uses a Corrective Retrieval-Augmented Generation (RAG) architecture to retrieve relevant information from uploaded university PDF documents.

The system consists of two main workflows: **Document Ingestion** and **Corrective RAG Retrieval**. It combines vector-based retrieval, Cross-Encoder reranking, evidence verification, query rewriting and retry mechanisms to generate evidence-based answers.

## 2. Document Ingestion Workflow

The document ingestion process prepares uploaded PDF documents for retrieval.

**Workflow:**

```text
PDF Upload
    |
    v
PDF Validation and Duplicate Checking
    |
    v
Text Extraction using PyMuPDF
    |
    v
Text Chunking
    |
    v
Embedding Generation
    |
    v
ChromaDB Vector Store
```

### Main Components

- **PDF Upload:** Accepts university PDF documents through the Streamlit application.
- **Validation:** Checks PDF format and identifies previously indexed documents.
- **Text Extraction:** Extracts document text using PyMuPDF.
- **Text Chunking:** Splits extracted text into smaller chunks using a recursive character text splitter.
- **Embedding Generation:** Converts document chunks into vector representations using `qwen3-embedding:0.6b`.
- **ChromaDB:** Stores document embeddings and associated metadata for retrieval.

## 3. Corrective RAG Retrieval Workflow

The Corrective RAG pipeline processes student questions and checks the relevance of retrieved evidence before generating answers.

**Workflow:**

```text
Student Question
       |
       v
Dense Vector Retrieval (Top 10)
       |
       v
Cross-Encoder Reranking
       |
       v
Select Top 3 Chunks
       |
       v
LLM Evidence Verification
       |
       +----------------------+
       |                      |
   SUFFICIENT             INSUFFICIENT
       |                      |
       v                      v
Generate Answer          Rewrite Query
       |                      |
       v                      v
Display Answer          Retry Retrieval
and Sources                  |
                              v
                       Cross-Encoder
                         Reranking
                              |
                              v
                       Select Top 3
                              |
                              v
                    Verify Evidence Again
                              |
                       +------+------+
                       |             |
                  SUFFICIENT    INSUFFICIENT
                       |             |
                       v             v
                Generate Answer   Abstain
                       |             |
                       v             v
                Display Answer   Display Insufficient
                 and Sources     Evidence Message
```

### Main Components

1. **Dense Retrieval:** Retrieves the top 10 candidate document chunks using vector similarity.
2. **Cross-Encoder Reranking:** Reorders retrieved chunks according to their relevance to the original question.
3. **Evidence Selection:** Selects the top three reranked chunks.
4. **Evidence Verification:** Uses the language model to classify the retrieved evidence as `SUFFICIENT` or `INSUFFICIENT`.
5. **Query Rewriting:** Reformulates the original question when the initial evidence is insufficient.
6. **Retry Retrieval:** Performs one additional retrieval and reranking attempt.
7. **Abstention:** Avoids generating an answer when the second evidence check remains insufficient.
8. **Answer Generation:** Generates an answer using retrieved evidence and provides supporting document names and page references.

## 4. Main System Components

| Component | Responsibility |
|---|---|
| Streamlit | Provides the application interface and document upload functionality. |
| PyMuPDF | Extracts text from PDF documents. |
| LangChain | Connects the retrieval, embedding and language model components. |
| Qwen3 Embedding | Generates document embeddings. |
| ChromaDB | Stores and retrieves document vectors. |
| Cross-Encoder | Reranks retrieved document chunks. |
| Llama 3.2 (3B) | Performs evidence verification, query rewriting and answer generation. |

## 5. Architecture Summary

The architecture combines document processing and corrective retrieval to support evidence-based question answering.

The document ingestion workflow creates a searchable university knowledge base. The Corrective RAG workflow retrieves and reranks relevant information, verifies its sufficiency and either generates an answer or abstains.

This architecture provides a structured approach to improving retrieval relevance and reducing unsupported answers in a university knowledge assistant.