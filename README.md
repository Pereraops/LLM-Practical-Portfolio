# PUSL 3205 – Large Language Models and Generative AI
## Practical Portfolio

This repository presents the practical work completed for **PUSL 3205 – Large Language Models and Generative AI**. It brings together the implementations, experiments, projects, evaluation evidence and documentation developed throughout the six laboratory sessions.

The portfolio demonstrates the progression of practical work from traditional machine learning and AI application prototyping to transformer-based language models, LLM fine-tuning, Retrieval-Augmented Generation (RAG), and tool-using AI agents.

## Table of Contents

1. [Module Overview](#1-module-overview)
2. [Laboratory Portfolio](#2-laboratory-portfolio)
3. [Technologies and Tools](#3-technologies-and-tools)
4. [Repository Structure](#4-repository-structure)
5. [Installation and Requirements](#5-installation-and-requirements)
6. [How to Use This Repository](#6-how-to-use-this-repository)
7. [Final Reflection](#7-final-reflection)
8. [Acknowledgement](#8-acknowledgement)

---

## 1. Module Overview

The purpose of this portfolio is to demonstrate practical knowledge and skills gained through implementing different concepts and techniques in Large Language Models and Generative AI.

The laboratory activities cover:

- Traditional machine learning and sentiment analysis.
- AI applications addressing everyday challenges.
- Transformer architecture and language model development.
- Parameter-efficient LLM fine-tuning.
- Retrieval-Augmented Generation and corrective retrieval techniques.
- Tool-using AI agents, memory and workflow automation.

Each laboratory includes its own README file, implementation files, supporting resources and relevant screenshots where applicable.

## 2. Laboratory Portfolio

| Laboratory | Topic | Main Practical Work |
|---|---|---|
| **Lab 01** | Machine Learning | Sentiment analysis using Bag-of-Words and Logistic Regression. |
| **Lab 02** | AI in Everyday Challenges | FoodLoop – a food inventory and waste management application prototype. |
| **Lab 03** | Tiny Transformer | Developing and training a small character-level Transformer language model. |
| **Lab 04** | LLM Fine-Tuning | Fine-tuning Qwen 2.5 using QLoRA for a computer shop customer-support task. |
| **Lab 05** | RAG Pipeline | Developing a Corrective and Evidence-Verified RAG university knowledge assistant. |
| **Lab 06** | AI Agents | Developing multiple-tool agents, persistent memory, RAG integration, Google Calendar integration and an n8n university assistant. |

### Laboratory Documentation

1. [Lab 01 – Machine Learning](Lab-01-Machine-Learning/README.md)
2. [Lab 02 – AI in Everyday Challenges](Lab%2002-AI%20Everyday%20Challenges/README.md)
3. [Lab 03 – Tiny Transformer](Lab-03-Tiny-Transformer/README.md)
4. [Lab 04 – LLM Fine-Tuning](Lab-04-Fine-Tune/README.md)
5. [Lab 05 – RAG Pipeline](Lab-05-RAG-Pipeline/README.md)
6. [Lab 06 – AI Agents](Lab-06-AI-Agents/README.md)

Each README provides the relevant laboratory overview, objectives, implementation details, configurations, results, evaluation evidence, observations, learning outcomes and conclusion.

## 3. Technologies and Tools

| Category | Technologies |
|---|---|
| Programming | Python, HTML, CSS, JavaScript |
| Machine Learning | Scikit-learn, Pandas, NumPy |
| Deep Learning | PyTorch |
| NLP and Transformers | Hugging Face Transformers, Tokenisation |
| LLMs and Fine-Tuning | Ollama, Qwen, Llama, PEFT, QLoRA |
| RAG and Vector Databases | LangChain, ChromaDB, Sentence Transformers |
| AI Agents | LangChain, Tool Binding |
| Application Development | Streamlit, HTML, CSS, JavaScript |
| API Development | FastAPI, Uvicorn |
| Workflow Automation | n8n, Docker |
| External Integrations | Google Calendar, Google Sheets, Google Docs, Gmail |
| Development Tools | Visual Studio Code, Jupyter Notebook, Git, GitHub |

*Technologies are used in different combinations depending on the requirements of each laboratory.*

## 4. Repository Structure

The repository is organised into individual laboratory folders, with a separate final reflection and an appendices folder containing the AI Declaration Form.

```text
LLM-Practical-Portfolio/
│
├── Lab-01-Machine-Learning/
│   ├── README.md
│   ├── dataset/
│   ├── notebooks/
│   ├── results/
│   └── screenshots/
│
├── Lab 02-AI Everyday Challenges/
│   ├── README.md
│   ├── presentation/
│   ├── prototype/
│   └── screenshots/
│
├── Lab-03-Tiny-Transformer/
│   ├── README.md
│   ├── notebooks/
│   ├── results/
│   └── screenshots/
│
├── Lab-04-Fine-Tune/
│   ├── README.md
│   ├── notebooks/
│   ├── results/
│   ├── bytehub-lora-adapter/
│   └── screenshots/
│
├── Lab-05-RAG-Pipeline/
│   ├── README.md
│   ├── Scripts/
│   ├── evaluation/
│   ├── data/
│   └── chroma_db/
│
├── Lab-06-AI-Agents/
│   ├── README.md
│   ├── Notebooks/
│   ├── Datasets/
│   ├── Test Files/
│   └── Screenshots/
│
├── Appendices/
│   └── AI_Declaration_Form.pdf
│
├── FINAL_REFLECTION.md
└── README.md
```

*This is a high-level overview. Refer to each laboratory README for its complete project structure and file descriptions.*

## 5. Installation and Requirements

The requirements vary depending on the laboratory. Some projects use Python libraries, while others require locally hosted language models, external services or workflow automation tools.

General requirements include:

- Python and Visual Studio Code.
- Jupyter Notebook.
- Git and GitHub.
- Required Python packages specified in individual laboratory requirements files.
- Ollama and the relevant language models for applicable laboratories.
- Docker and n8n for the workflow automation implementation.
- Appropriate Google API access and authentication for Google integrations.

Refer to the individual laboratory README files for the exact installation instructions, dependencies and configuration requirements.

## 6. How to Use This Repository

1. Clone the repository:

```bash
git clone https://github.com/Pereraops/LLM-Practical-Portfolio.git
```

2. Open the repository in Visual Studio Code.
3. Navigate to the laboratory folder you want to explore.
4. Open its `README.md` to understand the implementation, configurations, results and instructions.
5. Follow the relevant setup and execution instructions provided in that laboratory's documentation.

**Note:** Some laboratories require additional datasets, model downloads, API credentials or external services. Refer to the relevant README before running the implementations.

## 7. Final Reflection

The final reflection summarises the overall learning experience across all six laboratory sessions, including the technical challenges encountered, skills and knowledge gained, possible future improvements and overall experience.

[Read the Final Reflection](FINAL_REFLECTION.md)

## 8. Acknowledgement

This portfolio was developed as part of the practical assessment for **PUSL 3205 – Large Language Models and Generative AI** at **NSBM Green University**.

Student: OPS Perera
