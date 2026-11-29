
# Lab 05 – Corrective and Evidence-Verified RAG


## Selected Lab Activity

**Group 3 – Corrective and Evidence-Verified RAG**

This practical activity focuses on developing an enhanced Retrieval-Augmented Generation (RAG) system with evidence verification, query rewriting, retry retrieval, and abstention mechanisms.

The implementation investigates whether corrective retrieval can reduce unsupported answers and improve abstention accuracy in a university knowledge assistant.


## 1. Laboratory Session

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Laboratory:** Lab Sheet 05 – Retrieval-Augmented Generation (RAG)  
**Group:** Group 3 – Corrective and Evidence-Verified RAG  
**Project:** University Knowledge Assistant

## 2. Objective

The objective of this practical activity is to develop an enhanced Retrieval-Augmented Generation (RAG) system that evaluates the quality and sufficiency of retrieved evidence before generating an answer.

The system incorporates a retrieval-quality checking mechanism and a query-rewriting retry process. If the retrieved evidence is insufficient, the system attempts another retrieval using a rewritten query. If sufficient evidence cannot be obtained, it abstains from answering.

The practical investigates whether these corrective mechanisms can reduce unsupported answers and improve the system's ability to abstain when reliable evidence is unavailable.



## 3. Tasks and Implementation

### 3.1 Document Ingestion

The system accepts PDF documents through the Streamlit application. Uploaded documents are validated and processed using PyMuPDF to extract their text.

The extracted text is divided into smaller chunks using a recursive character text splitter with a chunk size of 1,000 characters and an overlap of 150 characters. Embeddings are generated using the `qwen3-embedding:0.6b` model and stored in a persistent ChromaDB vector database.

### 3.2 Basic Retrieval

The baseline RAG implementation retrieves the three most similar document chunks using dense vector similarity search. The retrieved content is passed to the language model to generate an answer based on the available document evidence.

### 3.3 Corrective Retrieval

The enhanced RAG implementation introduces the following mechanisms:

- **Dense Retrieval:** Retrieves the top 10 candidate document chunks.
- **Cross-Encoder Reranking:** Uses `cross-encoder/ms-marco-MiniLM-L-6-v2` to rerank retrieved chunks according to their relevance to the question.
- **Evidence Selection:** Selects the top three reranked chunks.
- **Evidence Verification:** Uses the language model to classify the retrieved evidence as `SUFFICIENT` or `INSUFFICIENT`.
- **Query Rewriting:** Rewrites the original question when the initial evidence is insufficient.
- **Retry Mechanism:** Performs one additional retrieval and reranking attempt.
- **Abstention:** Abstains from generating an answer when the evidence remains insufficient.

### 3.4 Answer Generation

When sufficient evidence is available, the language model generates an answer using the retrieved document context. The application displays the answer together with its supporting document sources and page references.

### 3.5 Technologies Used

- Python
- Streamlit
- LangChain
- Ollama
- Llama 3.2 (3B)
- Qwen3 Embedding (0.6B)
- ChromaDB
- PyMuPDF
- Recursive Character Text Splitter
- Sentence Transformers Cross-Encoder



### 3.6 System Architecture

The system consists of two main workflows:

**Document Ingestion Workflow**

PDF Upload → Validation → Text Extraction → Text Chunking → Embedding Generation → ChromaDB Vector Store

**Corrective RAG Workflow**

Student Question → Dense Retrieval (Top 10) → Cross-Encoder Reranking → Top 3 Evidence Selection → Evidence Verification

- If evidence is sufficient, the system generates a grounded answer with source references.
- If evidence is insufficient, the system rewrites the query and retries retrieval.
- If the second evidence check is also insufficient, the system abstains from answering.

The detailed architecture diagram is available in:

`evaluation/corrective_rag_architecture.md`

## 4. Results and Evidence

### 4.1 Experimental Setup

The Basic RAG and Corrective RAG implementations were evaluated using six test questions based on the available university documents.

The evaluation covered:
- Questions answerable from the documents.
- Questions requiring specific assessment information.
- Questions involving unavailable information.
- The system's ability to identify insufficient evidence and abstain.

### 4.2 Experimental Results

| Evaluation Metric | Basic RAG | Corrective RAG |
|---|---:|---:|
| Correct answers | 2 | 1 |
| Correct abstentions | 1 | 1 |
| Mostly correct answers | 0 | 1 |
| Partially correct answers | 3 | 3 |
| **Strict accuracy** | **50%** | **33.3%** |

Strict accuracy counts only fully correct answers and correct abstentions as successful outcomes. Mostly correct and partially correct answers are not counted as fully successful.

The strict accuracy calculations are:

- **Basic RAG:** (2 + 1) / 6 × 100 = 50%
- **Corrective RAG:** (1 + 1) / 6 × 100 = 33.3%

### 4.3 Retry Mechanism Results

Two out of six test cases triggered the retry mechanism.

- **T02:** The initial evidence check returned `INSUFFICIENT`. After query rewriting and retrieval, the second check returned `SUFFICIENT`.
- **T03:** Both evidence checks returned `INSUFFICIENT`, and the system correctly abstained.

The retry mechanism recovered sufficient evidence in one of the two retry attempts (50%).

### 4.4 Supporting Evidence

The evaluation files are available in the `evaluation/` directory:

- `evaluation_dataset.csv` – Test questions, reference answers and evaluation records.
- `comparison_results.csv` – Basic RAG and Corrective RAG comparison.
- `retry_analysis.csv` – Retry mechanism results.
- `corrective_rag_architecture.md` – Proposed system architecture.
- `experimental_analysis.md` – Detailed experimental findings and limitations.
- `screenshots/` – Application screenshots showing the six Corrective RAG test cases, stored in `evaluation/screenshots/`.

## 5. Observations

The experimental results provided several observations about the performance of the two RAG approaches.

1. Basic RAG achieved 50% strict accuracy, while Corrective RAG achieved 33.3% strict accuracy on the six-question evaluation dataset.
2. Corrective RAG successfully used query rewriting and a second retrieval attempt to recover sufficient evidence for T02. However, the generated answer still contained an incorrect assessment weighting.
3. For T03, the system correctly abstained after both evidence checks identified insufficient evidence.
4. Corrective RAG improved the response to T06 from `PARTIALLY_CORRECT` to `MOSTLY_CORRECT` by covering more of the important portfolio submission requirements. However, GitHub is not the only permitted platform.
5. The evidence checker produced a false-positive `SUFFICIENT` decision for T05, allowing unsupported inferences in the generated answer.

### Limitations

- The evaluation dataset contained only six questions.
- The evidence checker relies on an LLM judgement and can incorrectly classify evidence as sufficient.
- Retrieval precision and recall were not systematically measured.
- Response latency and computational costs were not systematically evaluated.
- The results cannot establish a statistically significant performance improvement.
- The evaluation relied on manual assessment of generated answers.

## 6. Learning Outcomes

Through this practical activity, the following learning outcomes were achieved:

- Understanding advanced Retrieval-Augmented Generation architectures.
- Implementing document ingestion, embedding generation and vector-based retrieval.
- Applying Cross-Encoder reranking to improve retrieval relevance.
- Developing evidence verification and query-rewriting mechanisms.
- Implementing retry and abstention strategies to improve answer reliability.
- Evaluating and comparing Basic RAG and Corrective RAG approaches.
- Identifying limitations and trade-offs in retrieval quality, answer reliability and system complexity.

The experiment demonstrated that corrective retrieval can support evidence recovery and appropriate abstention. However, the evaluation also highlighted limitations in evidence verification, including false-positive decisions. Further improvements and larger-scale evaluation are necessary to improve overall answer reliability.

## 7. Installation and Usage

### 7.1 Prerequisites

Before running the application, ensure the following are installed:

- Python
- Ollama
- Git

### 7.2 Clone the Repository

```bash
git clone https://github.com/Pereraops/LLM-Practical-Portfolio.git
cd LLM-Practical-Portfolio/Lab-05-RAG-Pipeline
```

### 7.3 Create and Activate a Virtual Environment

On Windows:

```powershell
python -m venv rag_env
rag_env\Scripts\activate
```

### 7.4 Install Dependencies

```bash
pip install -r requirements.txt
```

### 7.5 Download the Required Ollama Models

```bash
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```

The Cross-Encoder model is loaded through Sentence Transformers when required.

### 7.6 Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the University Knowledge Assistant.

### 7.7 Using the Application

1. Upload the required university PDF documents.
2. Process the documents to create the vector database.
3. Enter a question related to the uploaded documents.
4. Review the generated answer and supporting sources.
5. If sufficient evidence cannot be retrieved, the system attempts a corrective retrieval or abstains from answering.

**Note:** The PDF documents and generated ChromaDB database are excluded from the Git repository. Users must upload their own documents when setting up the application.
