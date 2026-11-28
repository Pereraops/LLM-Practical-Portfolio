flowchart TD
    subgraph INGESTION["Document Ingestion"]
        A[Upload PDF] --> B[Validate PDF and Check Duplicates]
        B --> C[Extract Text using PyMuPDF]
        C --> D[Split Text into Chunks]
        D --> E[Generate Embeddings]
        E --> F[(ChromaDB Vector Store)]
    end

    subgraph RETRIEVAL["Corrective RAG"]
        G[Student Question] --> H[Dense Vector Retrieval]
        F --> H
        H --> I[Retrieve Top 10 Chunks]
        I --> J[CrossEncoder Reranking]
        J --> K[Select Top 3 Chunks]
        K --> L[LLM Evidence Checker]
        L -->|SUFFICIENT| M[Generate Grounded Answer]
        M --> N[Display Answer and Sources]
        L -->|INSUFFICIENT| O[Rewrite Search Query]
        O --> P[Retry Retrieval]
        P --> Q[CrossEncoder Reranking]
        Q --> R[Select Top 3 Retry Chunks]
        R --> S[Check Evidence Against Original Question]
        S -->|SUFFICIENT| M
        S -->|INSUFFICIENT| T[Abstain]
        T --> U[Display Insufficient Evidence Message]
    end
