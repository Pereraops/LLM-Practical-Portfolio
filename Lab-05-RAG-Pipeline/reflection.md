
# Lab 05 – Final Reflection: Retrieval-Augmented Generation (RAG)

## Overview

In Lab 05, I developed a University AI Assistant using Retrieval-Augmented Generation (RAG). The system retrieves relevant information from uploaded university PDF documents and uses a Large Language Model (LLM) to generate answers based on the retrieved evidence.

## Knowledge and Skills Gained

Through this practical activity, I gained hands-on experience with:

- PDF document loading and text extraction using PyMuPDF.
- Text chunking using RecursiveCharacterTextSplitter.
- Generating text embeddings using the Ollama embedding model.
- Storing and retrieving document embeddings using ChromaDB.
- Building a basic RAG pipeline using similarity search.
- Implementing Corrective RAG with CrossEncoder reranking.
- Evaluating retrieved evidence before generating answers.
- Rewriting queries and retrying retrieval when evidence is insufficient.
- Developing an interactive application using Streamlit.
- Organizing Python modules and managing project dependencies.

## Implementation and Experimentation

I implemented two RAG approaches for comparison.

**1. Basic RAG**

The baseline pipeline retrieves the three most relevant document chunks from ChromaDB and passes them to the LLM to generate an answer. It does not include reranking, evidence checking or query rewriting.

**2. Corrective RAG**

The advanced pipeline retrieves relevant document chunks, reranks them using a CrossEncoder, checks evidence quality, and attempts query rewriting and retrieval again when the initial evidence is insufficient. It generates an answer only when the evidence passes the checking stage.

I also developed a Streamlit interface that allows users to upload university PDF documents, manage stored documents and ask questions through a chat interface.

## Challenges and Solutions

One of the main challenges was organizing the Python modules after moving the application files into a separate Scripts folder. This initially caused import errors when running the Streamlit application. I resolved the issue by correcting the module imports and testing the application again.

Another challenge occurred during evidence checking. The LLM initially classified relevant retrieved information as insufficient evidence. I investigated the retrieved context and improved the evidence-checking process by introducing a keyword-matching fallback.

These experiences helped me understand the importance of debugging, testing and evaluating individual stages of a RAG pipeline.

## Limitations and Improvements

Although the application successfully retrieves university information and generates evidence-based answers, some limitations remain.

- The quality of answers depends on the relevance and quality of uploaded documents.
- Incorrect document retrieval can affect the final answer.
- Keyword-based evidence checking is a heuristic and may produce false positives or false negatives.
- The retry mechanism requires further testing with questions where the initial retrieval is genuinely insufficient.
- Further evaluation is needed to compare the accuracy and reliability of Basic RAG and Corrective RAG.

Future improvements could include testing with a larger evaluation dataset, improving evidence verification and measuring retrieval and answer quality using suitable evaluation metrics.

## Personal Reflection

This practical activity improved my understanding of how Large Language Models can be combined with external knowledge sources to build domain-specific question-answering systems.

I gained practical experience with document processing, vector databases, embeddings, retrieval, reranking and LLM-based answer generation. I also learned that generating an answer is not enough; the retrieved information must be relevant and reliable.

Overall, Lab 05 strengthened my practical understanding of RAG architectures and provided a foundation for developing more advanced AI agents that can use external knowledge sources.
