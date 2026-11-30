
"""Basic RAG baseline for experimental comparison.

Workflow:
Question -> ChromaDB similarity retrieval -> LLM answer generation.
No reranking, evidence checking, query rewriting or retry.
"""

# Import the language model and message classes
# pyrefly: ignore[missing-import]
from langchain_ollama import ChatOllama

# pyrefly: ignore[missing-import]
from langchain_core.messages import SystemMessage, HumanMessage

# Import the vector database connection
from ingest import get_vectorstore


# Model configuration
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Number of document chunks to retrieve
RETRIEVAL_K = 3

# Message returned when sufficient evidence is unavailable
ABSTENTION_MESSAGE = (
    "I couldn't find sufficient evidence in the "
    "available university documents to answer "
    "this question accurately."
)


# Basic RAG pipeline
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

    # Step 2: Handle empty retrieval results
    if not docs:
        return {
            "answer": ABSTENTION_MESSAGE,
            "sources": []
        }

    # Step 3: Prepare retrieved context and source details
    context_parts = []
    sources = []

    # Extract document names, page numbers and content
    for i, doc in enumerate(docs, start=1):

        filename = doc.metadata.get(
            "filename",
            "Unknown document"
        )

        # Convert the page number to a human-readable format
        page = doc.metadata.get(
            "page",
            0
        ) + 1

        # Add the retrieved content to the context
        context_parts.append(
            f"[Source {i}]\n"
            f"Document: {filename}\n"
            f"Page: {page}\n"
            f"Content: {doc.page_content}"
        )

        # Store the source document details
        sources.append({
            "document": filename,
            "page": page
        })

    # Combine all retrieved chunks into one context
    context = "\n\n".join(context_parts)

    # Step 4: Define instructions for answer generation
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

    # Step 5: Generate an answer using the retrieved context
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(
            content=(
                f"Question:\n{question}\n\n"
                f"Retrieved evidence:\n{context}"
            )
        )
    ])

    # Step 6: Return the generated answer and source details
    return {
        "answer": response.content,
        "sources": sources
    }
