# PUSL 3205 – Large Language Models and Generative AI

# Labsheet 06: Building Tool-Using AI Agents

This laboratory explores the development of AI agents that can interact with external tools, maintain persistent memory, retrieve information using Retrieval-Augmented Generation (RAG), connect with Google services, and automate multi-step tasks using n8n.

## Table of Contents

1. [Laboratory Overview and Objectives](#1-laboratory-overview-and-objectives)
2. [Technologies and Tools](#2-technologies-and-tools)
3. [Project Structure](#3-project-structure)
4. [Part A – Calculator and Multiple-Tool AI Agent](#4-part-a--calculator-and-multiple-tool-ai-agent)
5. [Part B – AI Agent with Persistent Memory](#5-part-b--ai-agent-with-persistent-memory)
6. [Part C – RAG-Powered AI Agent](#6-part-c--rag-powered-ai-agent)
7. [Part D – Google Calendar AI Agent](#7-part-d--google-calendar-ai-agent)
8. [Part E – Intelligent University Assistant Using n8n](#8-part-e--intelligent-university-assistant-using-n8n)
9. [Configuration and Installation](#9-configuration-and-installation)
10. [How to Run](#10-how-to-run)
11. [Testing, Evidence and Evaluation](#11-testing-evidence-and-evaluation)
12. [Observations and Limitations](#12-observations-and-limitations)
13. [Learning Outcomes](#13-learning-outcomes)
14. [Conclusion](#14-conclusion)

---

## 1. Laboratory Overview and Objectives

The aim of this laboratory was to develop practical AI agents capable of understanding user instructions, selecting appropriate tools, and performing tasks beyond ordinary text generation.

The work progresses from Python-based tool-using agents to persistent memory, RAG integration, Google Calendar operations, and a multi-service university assistant built with n8n.

**Objectives**

- Develop calculator and multiple-tool agents using LangChain and Ollama.
- Implement persistent memory using SQLite.
- Integrate an existing RAG pipeline into an AI agent.
- Connect an agent to Google Calendar using OAuth 2.0.
- Build an n8n AI Agent connected to RAG and Google services.
- Automate university-related tasks with appropriate user approval for sensitive actions.

## 2. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python, LangChain | Agent development and tool integration |
| Ollama – Llama 3.2 (3B) | Locally hosted language model |
| SQLite | Persistent memory storage |
| ChromaDB, Sentence Transformers | Existing RAG retrieval and reranking components |
| PyAutoGUI, PyGetWindow | Windows desktop application interaction |
| psutil | System information retrieval |
| Google Calendar API | Calendar event creation and retrieval |
| Google Sheets, Google Docs, Gmail | Student record operations, report generation and notifications |
| Google OAuth 2.0 | Google service authentication |
| FastAPI, Uvicorn | Exposing the existing RAG pipeline through an API |
| n8n, Docker | Visual AI workflow automation |
| Visual Studio Code | Development environment |

## 3. Project Structure

The project is organised into five practical parts, with separate implementation files and screenshot folders.

```text
Lab-06-AI-Agents/
│
├── Notebooks/
│   ├── Part-A/
│   │   ├── calculator_agent.py
│   │   └── multitool_agent.py
│   ├── Part-B/
│   │   └── memory_agent.py
│   ├── Part-C/
│   │   └── rag_agent.py
│   ├── Part-D/
│   │   └── calendar_agent.py
│   └── Part-E/
│       └── n8n_workflow.json
│
├── Datasets/
│   └── NSBM_Demo_Student_Records_Lab06.xlsx
│
├── Test Files/
│   └── Part-A/
│       └── test.txt
│
├── Screenshots/
│   ├── Part-A/
│   ├── Part-B/
│   ├── Part-C/
│   ├── Part-D/
│   └── Part-E/
│
├── requirements.txt
├── README.md
└── .gitignore
```

**Important supporting files**

| File | Description |
|---|---|
| `calculator_agent.py` | Implements the calculator agent. |
| `multitool_agent.py` | Implements the agent with multiple desktop and system tools. |
| `memory_agent.py` | Implements SQLite memory storage, retrieval and calculation. |
| `rag_agent.py` | Integrates calculator, memory search and RAG search tools. |
| `calendar_agent.py` | Implements Google Calendar operations. |
| `n8n_workflow.json` | Exported workflow configuration for Part E. |
| `NSBM_Demo_Student_Records_Lab06.xlsx` | Fictional student records used for workflow testing. |
| `requirements.txt` | Lists the Python dependencies. |
| `.gitignore` | Excludes local and sensitive files from version control. |

**Related Lab 05 dependency:** Parts C and E reuse the existing Corrective RAG implementation and API from `Lab-05-RAG-Pipeline`. The RAG pipeline is not duplicated in this project.

---

## 4. Part A – Calculator and Multiple-Tool AI Agent

### Implementation

The first part developed a calculator agent and extended it into a multiple-tool agent using Llama 3.2 (3B), Ollama and LangChain.

The multiple-tool agent was equipped with six tools:

| Tool | Function |
|---|---|
| Calculator | Performs mathematical calculations using Windows Calculator. |
| Date and Time | Retrieves the current Sri Lankan date and time. |
| Notepad | Opens Notepad and writes user-provided text. |
| File Search | Searches for files by extension or directory. |
| File Creation | Creates text files with specified content. |
| System Information | Retrieves operating system, processor, CPU and RAM information. |

LangChain tool binding and an agent execution loop allow the model to select and execute the relevant tool. Duplicate tool-call prevention was also implemented.

**Implementation files:** `calculator_agent.py`, `multitool_agent.py`

### Testing and Evidence

The six tools were tested using different user instructions. The evidence demonstrates calculator execution, date and time retrieval, desktop interaction, file operations and system information retrieval.

**Selected evidence**

| Evidence | Description |
|---|---|
| [Calculator test](Screenshots/Part-A/01_Calculator_Test.png) | Calculator tool execution. |
| [Notepad test](Screenshots/Part-A/03_Notepad_Test.png) | Opening Notepad and entering text. |
| [File search test](Screenshots/Part-A/04_File_Search_Test.png) | Searching for files. |
| [System information test](Screenshots/Part-A/06_System_Information_Test.png) | Retrieving computer specifications. |

The remaining Part A screenshots are available in `Screenshots/Part-A/`.

**Test file:** `Test Files/Part-A/test.txt` contains the sample text `Hello World`.

### Observations

The agent demonstrated how an LLM can select external tools based on user instructions. Desktop automation and file operations extended the agent's functionality beyond text-based responses.

---

## 5. Part B – AI Agent with Persistent Memory

### Implementation

The calculator agent was extended with persistent memory using SQLite. A database named `memory.db` stores user-provided information in a `memories` table.

The table contains an identifier, stored information and creation timestamp. Two LangChain tools were implemented:

- **Save Memory:** Stores information and checks for duplicate records.
- **Search Memory:** Retrieves relevant stored information using keywords.

The calculator was also integrated using a restricted mathematical expression evaluator based on Python's Abstract Syntax Tree (AST) module.

**Implementation file:** `Notebooks/Part-B/memory_agent.py`

### Configuration and Testing

The database is initialised automatically when the agent runs. The agent was tested for saving information, retrieving previously stored memories and performing calculations.

| Evidence | Description |
|---|---|
| [Save memory](Screenshots/Part-B/01_Save_Memory_Test.png) | Demonstrates saving user information. |
| [Retrieve memory](Screenshots/Part-B/02_Retrieve_Memory_Test.png) | Demonstrates retrieving stored information. |
| [SQLite verification](Screenshots/Part-B/04_SQLite_Database_Verification.png) | Verifies records in the SQLite database. |

The calculator integration is also demonstrated in `03_Memory_Agent_Calculator_Test.png`.

### Observations

SQLite provides persistent storage across agent sessions. Combining memory retrieval with calculation allows the agent to handle different requests while reusing previously stored information.

---

## 6. Part C – RAG-Powered AI Agent

### Implementation

This part integrates three tools into a single AI agent:

1. **Calculator:** Performs mathematical calculations.
2. **Memory Search:** Retrieves previously stored information from Part B.
3. **RAG Search:** Retrieves university-related information from the existing Lab 05 Corrective RAG pipeline.

The RAG tool reuses the `ask_university()` function from `Lab-05-RAG-Pipeline/Scripts/rag_pipeline.py`, avoiding the need to build a separate retrieval pipeline.

Retrieved responses can include source document names and page numbers, helping identify the supporting university documents.

**Implementation file:** `Notebooks/Part-C/rag_agent.py`

### Testing and Evidence

| Evidence | Description |
|---|---|
| [RAG search test](Screenshots/Part-C/01_rag_search_test.png) | Demonstrates university information retrieval. |
| [Memory search test](Screenshots/Part-C/03_Memory_Search_Test.png) | Demonstrates retrieval of stored information. |

The calculator test is available as `02_Calculator_Test.png` in the same folder.

### Observations

The agent selects between calculation, memory retrieval and document-based information retrieval. Reusing the Lab 05 pipeline provides access to the existing university knowledge base and its source information.

---

## 7. Part D – Google Calendar AI Agent

### Implementation

This part integrates Google Calendar with the Llama 3.2 (3B) agent using LangChain and the Google Calendar API.

Google OAuth 2.0 authentication was configured through a Desktop OAuth client. Two tools were implemented:

| Tool | Function |
|---|---|
| `create_calendar_event` | Creates an event using its title, start and end times, and optional description. |
| `check_today_schedule` | Retrieves events scheduled for the current day. |

The implementation uses the `Asia/Colombo` time zone. Event validation checks that the end time is later than the start time.

**Implementation file:** `Notebooks/Part-D/calendar_agent.py`

### Authentication Configuration

The local authentication files are:

- `credentials.json` – OAuth client credentials.
- `token.json` – Generated authentication token.

These files must remain local and must not be committed to GitHub.

### Testing and Evidence

| Evidence | Description |
|---|---|
| [Today's schedule](Screenshots/Part-D/01_Today_Schedule_Test.png) | Retrieves the current day's calendar events. |
| [Create event](Screenshots/Part-D/02_Create_Event_Test.png) | Demonstrates calendar event creation. |
| [Event verification](Screenshots/Part-D/03_Event_Description_Verification.png) | Verifies the created event details in Google Calendar. |

### Observations

The agent successfully connects natural-language requests with calendar operations. OAuth authentication provides authorised access, while local time-zone handling supports Sri Lankan calendar scheduling.

---

## 8. Part E – Intelligent University Assistant Using n8n

### Implementation

The final practical part develops a university assistant using n8n, Docker, Ollama and Google services. The n8n AI Agent receives requests through its chat interface and selects connected tools according to the user's intent.

The workflow uses the locally hosted Llama 3.2 (3B) model and includes conversational memory.

### Workflow Components and Integrations

| Component | Implementation |
|---|---|
| AI Agent and Ollama | Interprets requests using the local LLM. |
| Simple Memory | Maintains conversational context. |
| HTTP Request | Connects to the Lab 05 RAG API. |
| Google Calendar | Retrieves events and creates events after user approval. |
| Google Sheets | Retrieves and updates student records. |
| Google Docs | Generates and inserts student reports. |
| Gmail | Sends email notifications. |

### Configuration

**Local services**

- n8n runs through Docker.
- Ollama provides `llama3.2:3b`.
- The n8n container connects to the local Ollama service using:

```text
http://host.docker.internal:11434
```

**RAG API integration**

The existing Lab 05 RAG API is accessed through:

```text
http://host.docker.internal:8000/ask
```

The API must be running for university document retrieval to work through n8n.

**Google Sheets**

The workflow uses a `Students` worksheet containing fictional demonstration records with the fields `Student_ID`, `Student_Name`, `Email`, `Course` and `Status`.

The configured operations retrieve rows and update a record using `Student_ID` as the matching column.

**Google Docs**

The assistant generates a student records report containing the total record count, status counts and student details. The generated content is inserted into the configured document:

`NSBM University Student Records and Academic Information Report`

**Gmail**

The Gmail integration sends a report notification, including a summary and document link when available. The configured workflow includes a confirmation step before sending.

**Calendar approval**

A human-review step requires explicit user approval before the calendar event creation operation proceeds.

### Testing and Evidence

The workflow was tested through the n8n chat interface. The following selected screenshots demonstrate the key integrations:

| Evidence | Description |
|---|---|
| [AI Agent calendar approval](Screenshots/Part-E/01_AI_Agent_Calendar_Approval_Success.png) | Demonstrates the approval-based calendar workflow. |
| [RAG API integration](Screenshots/Part-E/03_RAG_API_Integration_Success.png) | Shows the connection to the existing RAG API. |
| [Google Sheets read](Screenshots/Part-E/05_Google_Sheets_Read_Success.png) | Demonstrates student record retrieval. |
| [Google Sheets update](Screenshots/Part-E/07_Google_Sheets_Update_Success.png) | Demonstrates updating a student record. |
| [Google Docs report](Screenshots/Part-E/11_Google_Docs_Report_Generation_Success.png) | Shows the generated report in Google Docs. |
| [Gmail integration](Screenshots/Part-E/13_Gmail_Integration_Success.png) | Demonstrates successful email integration. |

Additional evidence, including Google Calendar verification, student record testing and report creation, is available in `Screenshots/Part-E/`.

### Observations

The workflow combines several independent services into one AI-assisted process. n8n handles orchestration, while the local LLM interprets requests and selects tools. Approval steps provide an additional safeguard for actions such as creating calendar events and sending notifications.

---

## 9. Configuration and Installation

### Prerequisites

- Python and Visual Studio Code.
- Ollama with the `llama3.2:3b` model.
- Required Python dependencies.
- Lab 05 RAG project for Parts C and E.
- Docker Desktop and n8n.
- Google API access and OAuth configuration for the required services.

### Install Python Dependencies

From the Lab 06 project directory:

```bash
python -m pip install -r requirements.txt
```

### Configure Ollama

Check the installed models:

```bash
ollama list
```

Download the model if it is not already available:

```bash
ollama pull llama3.2:3b
```

### Configure Google Calendar for Part D

1. Enable Google Calendar API in Google Cloud Console.
2. Configure a Desktop OAuth client.
3. Download the OAuth credentials.
4. Save the file as `credentials.json` in the Lab 06 project root.
5. Run the calendar agent and complete the account authorisation process.

The application generates `token.json` after authorisation. Both files must remain excluded from version control.

### Start n8n and the Lab 05 RAG API

Start the existing n8n Docker container:

```bash
docker start n8n
```

Open:

```text
http://localhost:5678
```

Start the RAG API from the Lab 05 project directory, using its configured Python environment:

```bash
python -m uvicorn rag_api:app --host 0.0.0.0 --port 8000
```

API documentation:

```text
http://localhost:8000/docs
```

Keep the API running while testing RAG functionality in n8n.

---

## 10. How to Run

Run the Python scripts from the `Lab-06-AI-Agents` project root after activating the appropriate Python environment.

| Part | Command |
|---|---|
| A – Calculator | `python .\Notebooks\Part-A\calculator_agent.py` |
| A – Multiple tools | `python .\Notebooks\Part-A\multitool_agent.py` |
| B – Memory agent | `python .\Notebooks\Part-B\memory_agent.py` |
| C – RAG agent | `python .\Notebooks\Part-C\rag_agent.py` |
| D – Calendar agent | `python .\Notebooks\Part-D\calendar_agent.py` |

**Part E – n8n workflow**

1. Start Ollama and the n8n Docker container.
2. Start the Lab 05 RAG API when RAG functionality is required.
3. Open `http://localhost:5678`.
4. Open or import `Notebooks/Part-E/n8n_workflow.json`.
5. Configure the required Google credentials in n8n.
6. Open the chat interface and submit a request.

The workflow JSON contains the workflow configuration; Google account credentials must be configured separately in the target n8n instance.

---

## 11. Testing, Evidence and Evaluation

Each practical part was tested independently to verify its main functionality.

| Part | Main evaluation focus |
|---|---|
| A | Tool selection, calculation, desktop interaction and file operations. |
| B | Memory storage, retrieval, duplicate checking and SQLite persistence. |
| C | Calculator, memory search and university document retrieval. |
| D | OAuth authentication, schedule retrieval and calendar event creation. |
| E | RAG API, calendar approval, Google Sheets operations, report generation and Gmail integration. |

The screenshots provide practical evidence of the implemented operations. The README includes selected screenshots that demonstrate important functionality, while the complete screenshot collections remain in their respective folders.

**Evaluation note:** The evidence demonstrates functional tests of the implemented tools and integrations. It should not be interpreted as a formal quantitative accuracy or performance benchmark.

---

## 12. Observations and Limitations

- Tool-using agents can perform external operations rather than only generate text.
- Persistent memory enables information to be reused across interactions.
- RAG integration supports university-related answers using an existing document knowledge base.
- Google APIs allow agents to interact with external services through authorised access.
- n8n simplifies the orchestration of multi-step workflows involving different applications.
- Local model execution depends on the availability of Ollama and the configured model.
- Google integrations require valid credentials, permissions and active connections.
- The Lab 05 RAG API must be running for the relevant integrations in Parts C and E.
- Tool execution and generated responses still require verification, particularly when handling student records or external actions.

**Possible improvements:** Expand the test cases, strengthen input validation and error handling, improve the evaluation of tool selection, and introduce more detailed logging for workflow failures.

---

## 13. Learning Outcomes

This laboratory strengthened my practical understanding of tool-using AI agents, LangChain, local LLM integration and persistent memory. It also provided experience in reusing RAG systems, connecting external APIs, configuring OAuth authentication and developing automated workflows using n8n.

I gained further experience in integrating Google Calendar, Sheets, Docs and Gmail, as well as applying human approval to selected actions and testing multi-step AI workflows.

---

## 14. Conclusion

This laboratory demonstrated how AI agents can combine language models with tools, memory, retrieval systems and external services to perform practical tasks.

The five parts progressed from basic calculator and multiple-tool agents to persistent memory, RAG integration, Google Calendar operations and a university assistant built using n8n. Overall, the practical work provided experience in developing connected AI systems that can retrieve information, interact with applications and automate university-related workflows.

---

## Security and Repository Notes

Sensitive information must not be committed to a public repository. This includes Google OAuth credentials, access tokens, API keys, passwords and private student information.

- Keep `credentials.json` and `token.json` excluded through `.gitignore`.
- Inspect `n8n_workflow.json` before committing to ensure it does not expose credentials or personal information.
- Configure Google credentials separately when importing the workflow into another n8n instance.
- Use only the fictional demonstration dataset included for practical testing; do not publish real student records.
- Keep generated local databases containing personal information out of the public repository.