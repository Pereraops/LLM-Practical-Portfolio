
"""Basic RAG baseline for experimental comparison.

Workflow:
Question -> ChromaDB similarity retrieval -> LLM answer generation.
No reranking, evidence checking, query rewriting or retry.
"""

# pyrefly: ignore[missing-import]
from langchain_ollama import ChatOllama

# pyrefly: ignore[missing-import]
from langchain_core.messages import SystemMessage, HumanMessage

from ingest import get_vectorstore


# --------------------------------------------------
# Model configuration
# --------------------------------------------------

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

RETRIEVAL_K = 3

ABSTENTION_MESSAGE = (
    "I couldn't find sufficient evidence in the "
    "available university documents to answer "
    "this question accurately."
)


# --------------------------------------------------
# Basic RAG pipeline
# --------------------------------------------------

def ask_university_baseline(question):
    """
    Basic RAG:
    Similarity retrieval -> Answer generation.
    """

    # Step 1: Retrieve relevant document chunks
    vectorstore = get_vectorstore()

    docs = vectorstore.similarity_search(
        question,
        k=RETRIEVAL_K
    )

    # Step 2: Handle empty retrieval
    if not docs:
        return {
            "answer": ABSTENTION_MESSAGE,
            "sources": []
        }

    # Step 3: Prepare retrieved context and sources
    context_parts = []
    sources = []

    for i, doc in enumerate(docs, start=1):

        filename = doc.metadata.get(
            "filename",
            "Unknown document"
        )

        page = doc.metadata.get(
            "page",
            0
        ) + 1

        context_parts.append(
            f"[Source {i}]\n"
            f"Document: {filename}\n"
            f"Page: {page}\n"
            f"Content: {doc.page_content}"
        )

        sources.append({
            "document": filename,
            "page": page
        })

    context = "\n\n".join(context_parts)

    # Step 4: Generate an answer directly
    system_prompt = """
You are a University AI Assistant.

Answer the student's question using only
the supplied university document context.

Rules:
1. Do not invent university information.
2. Do not use outside knowledge.
3. Cite supporting evidence using [Source N].
4. If the context does not contain the answer,
   clearly state that the information is unavailable.
5. If documents conflict, explain the conflict.
6. Keep the answer clear and concise.
"""

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(
            content=(
                f"Question:\n{question}\n\n"
                f"Retrieved evidence:\n{context}"
            )
        )
    ])

    return {
        "answer": response.content,
        "sources": sources
    }
