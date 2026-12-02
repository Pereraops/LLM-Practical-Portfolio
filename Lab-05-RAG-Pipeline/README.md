# PUSL3205 – Lab 05: Corrective and Evidence-Verified RAG Pipeline

## 1. Lab Details and Overview

| Detail | Description |
|---|---|
| Module | PUSL3205 – Large Language Models and Generative AI |
| Laboratory | Lab Sheet 05 – Retrieval-Augmented Generation (RAG) |
| Selected Activity | Group 3 – Corrective and Evidence-Verified RAG |
| Project | University Knowledge Assistant |
| Main Technologies | Python, LangChain, Streamlit, Ollama and ChromaDB |

This practical focuses on developing an enhanced Retrieval-Augmented Generation (RAG) system that verifies retrieved evidence before generating answers.

The project extends a Basic RAG pipeline by introducing Cross-Encoder reranking, evidence verification, query rewriting, retry retrieval and abstention mechanisms.

The system was developed as a document-based University Knowledge Assistant that answers questions using uploaded university PDF documents.

## 2. Objectives

- Understand the architecture and working principles of Retrieval-Augmented Generation.
- Develop a document ingestion and retrieval pipeline.
- Generate embeddings and store document chunks in ChromaDB.
- Implement dense vector retrieval and Cross-Encoder reranking.
- Develop evidence verification and query rewriting mechanisms.
- Implement retry retrieval when initial evidence is insufficient.
- Apply abstention when reliable evidence cannot be obtained.
- Compare Basic RAG and Corrective RAG using experimental results.

## 3. Theoretical Background

### Retrieval-Augmented Generation (RAG)

Retrieval-Augmented Generation combines information retrieval with language generation. Instead of depending only on knowledge stored in a language model, the system retrieves relevant information from an external knowledge base and uses it as context when generating an answer.

### Corrective RAG

Corrective RAG extends the basic retrieval process by checking the relevance and sufficiency of retrieved information before generating an answer.

The practical incorporates:

- **Dense Retrieval:** Finds relevant document chunks using vector similarity.
- **Cross-Encoder Reranking:** Reorders retrieved chunks according to their relevance.
- **Evidence Verification:** Checks whether retrieved information contains relevant evidence.
- **Query Rewriting:** Reformulates the original question when evidence is insufficient.
- **Retry Retrieval:** Performs one additional retrieval attempt using the rewritten query.
- **Abstention:** Avoids generating an answer when sufficient evidence cannot be obtained.

These mechanisms aim to reduce unsupported answers and improve answer reliability.

## 4. Technologies and Model Configuration

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web application |
| LangChain | RAG pipeline development |
| Ollama | Local LLM and embedding model execution |
| Llama 3.2 (3B) | Answer generation and evidence verification |
| Qwen3 Embedding (0.6B) | Document embedding generation |
| ChromaDB | Persistent vector database |
| PyMuPDF | PDF text extraction |
| Recursive Character Text Splitter | Document chunking |
| Sentence Transformers | Cross-Encoder reranking |

### Model and Pipeline Configuration

| Configuration | Value |
|---|---|
| Language model | `llama3.2:3b` |
| Temperature | 0 |
| Embedding model | `qwen3-embedding:0.6b` |
| Chunk size | 1,000 characters |
| Chunk overlap | 150 characters |
| Basic RAG retrieval | Top 3 chunks |
| Corrective RAG retrieval | Top 10 chunks |
| Reranking model | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| Final selected chunks | Top 3 |
| Maximum retry attempts | 1 |
| Vector database | ChromaDB |
| Collection name | `university_knowledge` |

## 5. System Architecture and Implementation

The practical was implemented through two main workflows.

### 5.1 Document Ingestion

Uploaded university PDF documents are processed through the following stages:

1. PDF upload and validation.
2. Duplicate document checking using SHA-256 hashing.
3. Text extraction using PyMuPDF.
4. Splitting extracted text into smaller chunks.
5. Generating embeddings using the Qwen3 embedding model.
6. Storing document chunks and metadata in ChromaDB.

### 5.2 Basic RAG Pipeline

The baseline implementation performs dense similarity retrieval and passes the retrieved document chunks to the language model for answer generation.

**Workflow:**

`Student Question → Dense Retrieval (Top 3) → Context Preparation → LLM Answer Generation`

### 5.3 Corrective RAG Pipeline

The enhanced implementation introduces additional evidence-verification and retrieval-correction stages.

**Workflow:**

`Student Question → Dense Retrieval (Top 10) → Cross-Encoder Reranking → Top 3 Evidence Selection → Evidence Verification`

- If the evidence is sufficient, the system generates an answer using the retrieved documents.
- If the evidence is insufficient, the system rewrites the question and performs one additional retrieval attempt.
- If the second evidence check is also insufficient, the system abstains from answering.

### 5.4 Application Interface

The Streamlit application provides:

- PDF document upload and processing.
- Display of uploaded documents.
- A chat interface for university-related questions.
- Generated answers with supporting document names and page references.
- An insufficient-evidence message when the system abstains.

The detailed architecture is available in [`corrective_rag_architecture.md`](corrective_rag_architecture.md).

## 6. Results and Experimental Evaluation

### 6.1 Experimental Setup

Basic RAG and Corrective RAG were evaluated using six university-related test questions (T01–T06).

The evaluation included questions involving available information, specific assessment details and information that was not present in the uploaded documents.

### 6.2 Overall Comparison

| Evaluation Metric | Basic RAG | Corrective RAG |
|---|---:|---:|
| Correct answers | 2 | 1 |
| Correct abstentions | 1 | 1 |
| Mostly correct answers | 0 | 1 |
| Partially correct answers | 3 | 3 |
| **Strict accuracy** | **50%** | **33.3%** |

Strict accuracy counts fully correct answers and correct abstentions as successful outcomes.

### 6.3 Retry Mechanism Evaluation

Two out of six test questions triggered the retry mechanism.

| Test Case | Initial Evidence | Retry Evidence | Outcome |
|---|---|---|---|
| T02 | Insufficient | Sufficient | Answer generated |
| T03 | Insufficient | Insufficient | System abstained |

The retry mechanism recovered sufficient evidence in one of the two retry attempts, giving a retry success rate of 50%.

### 6.4 Key Evaluation Findings

- Basic RAG achieved higher strict accuracy than Corrective RAG in this experiment.
- Corrective RAG successfully recovered sufficient evidence for T02 through query rewriting and retry retrieval.
- Both systems correctly abstained on T03 when the requested information was unavailable.
- Corrective RAG improved the T06 result from partially correct to mostly correct.
- The evidence checker produced a false-positive `SUFFICIENT` decision for T05, allowing unsupported information in the generated response.

The results show that adding corrective retrieval mechanisms does not automatically guarantee better overall accuracy.

Detailed experimental findings and limitations are documented in [`experimental_analysis.md`](experimental_analysis.md).

## 7. Screenshots and Implementation Evidence

The following screenshots provide selected evidence of the practical implementation. All screenshots are retained in the `evaluation/screenshots/` directory.

| Screenshot | Evaluation |
|---|---|
| [T01 – Corrective RAG](evaluation/screenshots/T01_corrective_rag_ui.webp) | Demonstrates the application's response to the first test question. |
| [T02 – Corrective RAG](evaluation/screenshots/T02_corrective_rag_ui.webp) | Shows the response after corrective retrieval recovered sufficient evidence. |
| [T02 – Retry Terminal Output](evaluation/screenshots/T02_retry_terminal(1).png) | Provides terminal evidence of query rewriting and the successful retry. |
| [T03 – Corrective RAG](evaluation/screenshots/T03_corrective_rag_ui.webp) | Demonstrates abstention when the requested information could not be verified. |
| [T04 – Corrective RAG](evaluation/screenshots/T04_corrective_rag_ui.webp) | Shows the application's response for test question T04. |
| [T05 – Corrective RAG](evaluation/screenshots/T05_corrective_rag_ui.webp) | Demonstrates the response associated with the false-positive evidence-verification decision. |
| [T06 – Corrective RAG](evaluation/screenshots/T06_corrective_rag_ui.webp) | Shows the system's response to the portfolio submission requirements question. |

The application and terminal screenshots provide evidence of both the retrieval process and the final user-facing responses.

## 8. Project Structure and File Descriptions

```text
Lab-05-RAG-Pipeline/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│
├── chroma_db/
│
├── Scripts/
│   ├── app.py
│   ├── baseline_rag_pipeline.py
│   ├── ingest.py
│   └── rag_pipeline.py
│
├── evaluation/
│   ├── basic_rag_outputs/
│   │   ├── T01.txt
│   │   ├── T02.txt
│   │   ├── T03.txt
│   │   ├── T04.txt
│   │   ├── T05.txt
│   │   └── T06.txt
│   │
│   ├── corrective_rag_outputs/
│   │   ├── T01.txt
│   │   ├── T02.txt
│   │   ├── T03.txt
│   │   ├── T04.txt
│   │   ├── T05.txt
│   │   └── T06.txt
│   │
│   ├── legacy_unverified_outputs/
│   │
│   ├── screenshots/
│   │
│   ├── comparison_results.csv
│   ├── evaluation_dataset.csv
│   └── retry_analysis.csv
│
├── corrective_rag_architecture.md
└── experimental_analysis.md
```

### Source Code and Supporting File Descriptions

| File / Folder | Description |
|---|---|
| `Scripts/app.py` | Implements the Streamlit interface, including PDF uploads, document processing, chat interaction and source display. |
| `Scripts/ingest.py` | Handles PDF validation, duplicate checking, text extraction, chunking, embedding generation and ChromaDB storage. |
| `Scripts/baseline_rag_pipeline.py` | Implements the Basic RAG baseline using dense similarity retrieval and LLM answer generation. |
| `Scripts/rag_pipeline.py` | Implements Corrective RAG, including reranking, evidence checking, query rewriting, retry retrieval and abstention. |
| `requirements.txt` | Lists the Python dependencies required to run the project. |
| `corrective_rag_architecture.md` | Contains the detailed architecture diagram and explanation of the document ingestion and Corrective RAG workflows. |
| `experimental_analysis.md` | Presents the experimental comparison, retry analysis, key findings, limitations and conclusion. |
| `evaluation_dataset.csv` | Contains the six test questions and their evaluation records. |
| `comparison_results.csv` | Stores the comparison results for Basic RAG and Corrective RAG. |
| `retry_analysis.csv` | Records the retry mechanism evaluation. |
| `basic_rag_outputs/` | Contains individual text outputs generated by the Basic RAG pipeline. |
| `corrective_rag_outputs/` | Contains individual text outputs generated by the Corrective RAG pipeline. |
| `legacy_unverified_outputs/` | Retains earlier unverified outputs for reference. These are archived separately and are not treated as final evaluation evidence. |
| `screenshots/` | Contains application and terminal screenshots documenting the practical implementation. |
| `data/` | Stores uploaded PDF documents processed by the application. |
| `chroma_db/` | Stores the persistent ChromaDB vector database. |

## 9. How to Run

### Prerequisites

- Python
- Ollama
- Git
- Required Python libraries listed in `requirements.txt`

### Setup

1. Open the `Lab-05-RAG-Pipeline` folder in Visual Studio Code.
2. Create and activate a virtual environment:

```powershell
python -m venv rag_env
rag_env\Scripts\activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Download the required Ollama models:

```bash
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```

5. Start the Streamlit application from the Lab 05 project root:

```bash
streamlit run Scripts/app.py
```

6. Open the local URL displayed in the terminal.

### Using the Application

1. Upload the required university PDF documents.
2. Select **Process Documents** to extract, split and index the documents.
3. Enter a university-related question in the chat interface.
4. Review the generated answer and its supporting document references.
5. Observe the corrective retrieval or abstention behaviour when evidence is insufficient.

**Note:** The Cross-Encoder model is loaded through Sentence Transformers when required. Uploaded PDF files and the generated ChromaDB database are local project data and may need to be recreated when setting up the application on another machine.

## 10. Observations, Limitations and Future Improvements

### Observations

- Basic RAG provided a straightforward retrieval and answer-generation approach.
- Cross-Encoder reranking helped select more relevant document chunks.
- Query rewriting successfully recovered sufficient evidence for one retry case.
- The abstention mechanism prevented answer generation when evidence remained insufficient.
- The evidence checker could still produce false-positive decisions.

### Limitations

- The evaluation dataset contained only six questions.
- LLM-based evidence verification was not always reliable.
- Some generated answers contained unsupported information.
- Retrieval precision, recall, response latency and computational cost were not systematically measured.
- The experiment does not establish a statistically significant performance difference between the two systems.

### Future Improvements

- Expand the evaluation dataset with more diverse university-related questions.
- Improve evidence verification using more reliable evaluation methods.
- Investigate retrieval precision and recall.
- Evaluate response latency and computational cost.
- Improve query rewriting and reranking strategies.
- Introduce more systematic answer-quality evaluation.

## 11. Learning Outcomes

Through this practical, I gained experience in:

- Understanding Basic RAG and Corrective RAG architectures.
- Developing PDF document ingestion pipelines.
- Generating embeddings and managing vector databases.
- Implementing dense retrieval and Cross-Encoder reranking.
- Developing evidence-verification and query-rewriting mechanisms.
- Implementing retry retrieval and abstention strategies.
- Building an interactive knowledge assistant using Streamlit.
- Evaluating and comparing different RAG approaches.
- Analysing experimental results and identifying system limitations.

## 12. Conclusion and References

### Conclusion

This practical demonstrated the development of a University Knowledge Assistant using Basic RAG and Corrective RAG approaches.

The enhanced pipeline introduced evidence verification, Cross-Encoder reranking, query rewriting and retry retrieval to improve the reliability of retrieved information.

Although Corrective RAG successfully recovered sufficient evidence in one retry case and correctly abstained when information was unavailable, it achieved lower strict accuracy than Basic RAG in the six-question evaluation.

The experiment highlighted that retrieval correction alone does not guarantee accurate answers. Reliable evidence verification, appropriate evaluation datasets and careful answer generation are essential for building dependable RAG applications.

Overall, this practical provided hands-on experience in developing, implementing and critically evaluating an end-to-end RAG system.

### References

- [LangChain Documentation](https://python.langchain.com/docs/introduction/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Ollama Documentation](https://docs.ollama.com/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Sentence Transformers Documentation](https://www.sbert.net/)
- [PyMuPDF Documentation](https://pymupdf.readthedocs.io/)