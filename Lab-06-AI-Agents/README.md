# PUSL 3205 – Large Language Models and Generative AI

# Labsheet 06: Building Tool-Using AI Agents

This repository contains the practical implementations for Labsheet 06. The laboratory explores tool-using AI agents, local language models, memory, Retrieval-Augmented Generation (RAG), Google Calendar integration, and workflow automation using n8n.

---

## Table of Contents

1. [Laboratory Overview](#1-laboratory-overview)
2. [Laboratory Objectives](#2-laboratory-objectives)
3. [Technologies and Tools](#3-technologies-and-tools)
4. [Project Structure](#4-project-structure)
5. [Part A – Calculator and Multiple-Tool AI Agent](#5-part-a--calculator-and-multiple-tool-ai-agent)
6. [Part B – AI Agent with Memory](#6-part-b--ai-agent-with-memory)
7. [Part C – RAG-Powered AI Agent](#7-part-c--rag-powered-ai-agent)
8. [Part D – Google Calendar AI Agent](#8-part-d--google-calendar-ai-agent)
9. [Part E – Intelligent University Assistant Using n8n](#9-part-e--intelligent-university-assistant-using-n8n)
10. [Installation and Setup](#10-installation-and-setup)
11. [How to Run the Project](#11-how-to-run-the-project)
12. [Testing and Evidence](#12-testing-and-evidence)
13. [Overall Learning Outcomes](#13-overall-learning-outcomes)
14. [Conclusion](#14-conclusion)
15. [Security and Repository Notes](#15-security-and-repository-notes)

---

## 1. Laboratory Overview

This laboratory focuses on developing AI agents capable of using external tools to perform tasks and interact with their environment.

The implementations use a locally hosted Large Language Model (LLM) through Ollama and the LangChain framework. The laboratory explores tool integration, agent execution, memory management, Retrieval-Augmented Generation (RAG), and interaction with external services using Python.

The final part extends the practical work into n8n to build an intelligent university assistant that connects an AI Agent with university information retrieval and Google services.

## 2. Laboratory Objectives

- Understand how AI agents interact with external tools.
- Integrate a locally hosted LLM using Ollama.
- Develop a calculator tool and a multiple-tool AI agent.
- Implement date and time retrieval, Notepad interaction, file search, file creation, and system information tools.
- Implement persistent memory using an SQLite database.
- Integrate an existing RAG pipeline into an AI agent.
- Integrate Google Calendar with an AI agent.
- Implement tools to create calendar events and retrieve today's schedule.
- Configure Google OAuth authentication.
- Understand how an AI agent selects and executes tools based on user instructions.
- Build an AI Agent workflow using n8n and Ollama.
- Connect the n8n AI Agent to RAG, Google Calendar, Google Sheets, Google Docs, and Gmail.
- Apply user approval before creating Google Calendar events and before sending email notifications.

## 3. Technologies and Tools

| Technology / Tool | Purpose |
|---|---|
| Python | Main programming language for Parts A–D and the RAG API |
| Ollama | Local LLM hosting |
| Llama 3.2 (3B) | Language model used by the local agents and n8n workflow |
| LangChain | Agent and tool integration |
| LangChain Ollama | Connecting LangChain with Ollama |
| SQLite | Persistent memory storage |
| ChromaDB | Vector database used by the RAG pipeline |
| Sentence Transformers | Document retrieval and reranking support |
| PyAutoGUI | Desktop automation |
| PyGetWindow | Windows application interaction |
| psutil | System information retrieval |
| Google Calendar API | Calendar event creation and schedule retrieval |
| Google Sheets | Student record retrieval and updates |
| Google Docs | Student report generation and document updates |
| Gmail | Email notifications |
| Google OAuth 2.0 | Authentication for Google services |
| Google API Client | Communicating with Google APIs |
| FastAPI | Exposing the existing RAG pipeline through an API |
| Uvicorn | Running the FastAPI application |
| n8n | Visual workflow automation and AI Agent orchestration |
| Docker | Running n8n in a container |
| HTTP Request | Connecting n8n to the Lab 05 RAG API |
| Visual Studio Code | Development environment |

## 4. Project Structure

The project is organised by laboratory part. Parts A–D contain Python implementations. Part E contains the exported n8n workflow. The RAG implementation and API remain in the separate Lab 05 project and are reused by Parts C and E.

```text
Lab-06-AI-Agents/
│
├── Notebooks/
│   ├── Part-A/
│   │   ├── calculator_agent.py
│   │   └── multitool_agent.py
│   │
│   ├── Part-B/
│   │   └── memory_agent.py
│   │
│   ├── Part-C/
│   │   └── rag_agent.py
│   │
│   ├── Part-D/
│   │   └── calendar_agent.py
│   │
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

### Related Lab 05 project

The following files remain in the Lab 05 RAG project. They should not be copied into the Lab 06 folder solely for Part E.

```text
Lab-05-RAG-Pipeline/
├── Scripts/
│   └── rag_pipeline.py
├── rag_api.py
├── data/
└── chroma_db/
```

**Important:** The actual Lab 05 folder may contain additional files. The structure above shows only the components relevant to the Lab 06 integration.

---

## 5. Part A – Calculator and Multiple-Tool AI Agent

### 5.1 Introduction

The first part involved developing a calculator AI agent and extending it into a multiple-tool AI agent using the Llama 3.2 (3B) model and LangChain.

The implementations demonstrate how an LLM can identify user requests, select appropriate tools, and execute external operations.

### 5.2 Calculator AI Agent

A calculator tool was created and registered with the LLM, allowing the agent to identify mathematical requests and execute calculations.

The implementation also uses PyAutoGUI and PyGetWindow to interact with the Windows Calculator application.

**Implementation file:** `Notebooks/Part-A/calculator_agent.py`

### 5.3 Multiple-Tool AI Agent

The calculator agent was extended by integrating multiple tools, allowing it to perform different tasks based on user instructions.

The following tools were implemented:

| Tool | Functionality |
|---|---|
| Calculator | Performs mathematical calculations using Windows Calculator. |
| Date and Time | Retrieves the current date and time in Sri Lanka. |
| Notepad | Opens Windows Notepad and writes user-provided text. |
| File Search | Searches for files by extension or searches for all files in a directory. |
| File Creation | Creates text files with user-provided content in a specified directory. |
| System Information | Retrieves operating system, processor, CPU core, and RAM information. |

The tools were registered with the LLM using LangChain's tool-binding functionality. An agent execution loop was implemented to process user requests, execute selected tools, and return results.

A duplicate tool-call prevention mechanism was also included to avoid repeating the same tool action within a single request.

**Implementation file:** `Notebooks/Part-A/multitool_agent.py`

### 5.4 Testing and Results

Each of the six tools was tested using appropriate user instructions. The agent successfully selected and executed the relevant tools.

| Screenshot | Description |
|---|---|
| `01_Calculator_Test.png` | Calculator tool execution |
| `02_Date_Time_Test.png` | Date and time retrieval |
| `03_Notepad_Test.png` | Opening Notepad and writing text |
| `04_File_Search_Test.png` | Searching for Python files |
| `05_File_Creation_Test.png` | Creating a text file |
| `06_System_Information_Test.png` | Retrieving computer specifications |

**Evidence location:** `Screenshots/Part-A/`

### 5.5 Test File

A sample text file named `test.txt` was created successfully with the content `Hello World`.

**Test file location:** `Test Files/Part-A/test.txt`

### 5.6 Observations

- The LLM can identify user requests and select appropriate tools.
- Tool integration allows an AI agent to perform tasks beyond generating text responses.
- PyAutoGUI enables interaction with desktop applications.
- File handling tools allow the agent to search for and create files.
- The duplicate tool-call prevention mechanism helps avoid repeated actions.

### 5.7 Learning Outcomes

Through this activity, I gained practical experience in creating tool-using AI agents, integrating external tools with an LLM, handling user requests, and automating desktop operations using Python.

---

## 6. Part B – Building an AI Agent with Memory

### 6.1 Introduction

In this section, the calculator AI agent was extended with a memory mechanism using an SQLite database.

The purpose of this implementation is to allow the AI agent to store user-provided information and retrieve previously stored information when required.

### 6.2 SQLite Database

An SQLite database named `memory.db` was created to provide persistent storage for the agent.

A table named `memories` was created with the following fields:

| Field | Description |
|---|---|
| id | Unique identifier for each memory record |
| information | Stores the information provided by the user |
| created_at | Stores the date and time when the information was saved |

The database is initialized automatically when the memory agent starts.

### 6.3 Memory Tools

Two memory tools were implemented using LangChain.

**Save Memory Tool**

The `save_memory` tool stores user-provided information in the SQLite database. It also checks for existing identical records to prevent duplicate entries.

**Search Memory Tool**

The `search_memory` tool searches the database using relevant keywords and retrieves matching stored information.

### 6.4 Calculator Integration

The calculator tool was integrated into the memory-enabled agent, allowing it to perform mathematical calculations alongside memory-related tasks.

A safe mathematical expression evaluator was implemented using Python's Abstract Syntax Tree (AST) module to restrict supported mathematical operations.

### 6.5 Agent Execution

The Llama 3.2 (3B) model was connected to the calculator, save memory, and search memory tools using LangChain.

A system prompt was defined to guide the agent on when to save information, retrieve stored memories, and perform calculations.

An agent execution loop was implemented to process user requests and execute the selected tools.

**Implementation file:** `Notebooks/Part-B/memory_agent.py`

**Database:** The SQLite database is generated automatically when the memory agent runs. The local database used during testing is excluded from the public repository because it may contain personal information.

### 6.6 Testing and Results

The memory-enabled agent was tested to verify its ability to save information, retrieve stored information, and perform mathematical calculations.

| Screenshot | Description |
|---|---|
| `01_Save_Memory_Test.png` | Saving user information |
| `02_Retrieve_Memory_Test.png` | Retrieving previously stored information |
| `03_Memory_Agent_Calculator_Test.png` | Performing calculations using the memory agent |
| `04_SQLite_Database_Verification.png` | Verifying stored records in SQLite |

**Evidence location:** `Screenshots/Part-B/`

### 6.7 Observations

- SQLite provides persistent storage for user information.
- The agent can retrieve previously saved information using relevant keywords.
- The system prompt guides the agent in selecting the appropriate tools.
- Duplicate checking helps prevent identical records from being stored repeatedly.
- Integrating memory and calculation tools expands the agent's capabilities.

### 6.8 Learning Outcomes

Through this activity, I gained practical experience in implementing persistent memory for an AI agent, working with SQLite databases, creating memory storage and retrieval tools, and integrating multiple tools with a locally hosted LLM.

---

## 7. Part C – Building a RAG-Powered AI Agent

### 7.1 Introduction

This section focuses on developing a RAG-powered AI agent by integrating three tools: a calculator, a memory search tool, and a RAG search tool.

The implementation uses the Llama 3.2 (3B) model through Ollama and the LangChain framework. The agent selects the appropriate tool based on the user's request.

The existing Corrective RAG pipeline developed in Labsheet 05 is reused to retrieve information from university documents.

### 7.2 AI Agent Tools

Three tools were implemented and registered with the LLM.

| Tool | Functionality |
|---|---|
| Calculator | Performs mathematical calculations and interacts with the Windows Calculator application. |
| Memory Search | Retrieves previously stored user information from the SQLite database created in Part B. |
| RAG Search | Retrieves relevant information from university documents using the existing Lab 05 Corrective RAG pipeline. |

### 7.3 Memory Search Tool

The memory search tool connects to the existing SQLite database from Part B.

It extracts relevant keywords from the user's query and searches the stored information to retrieve matching records.

A fallback mechanism was also included to retrieve recent memory records when the query does not contain useful search keywords.

**Database location:** `Notebooks/Part-B/memory.db`

### 7.4 RAG Search Tool

The RAG search tool reuses the `ask_university()` function from the Lab 05 Corrective RAG implementation.

Instead of creating a separate RAG pipeline, the existing implementation is imported and integrated into the Part C agent.

The tool retrieves relevant information from the university knowledge base and returns the generated answer together with available source document names and page numbers.

This allows the agent to answer questions about university modules, practical assignments, and assessment requirements using the provided university documents.

**Reused implementation:** `Lab-05-RAG-Pipeline/Scripts/rag_pipeline.py`

### 7.5 Calculator Tool

The calculator tool uses a safe mathematical expression evaluator implemented with Python's AST module.

The expression is validated and evaluated using a restricted set of mathematical operators. PyAutoGUI and PyGetWindow are used to interact with the Windows Calculator application.

### 7.6 Agent Execution

The Llama 3.2 (3B) model was connected to all three tools using LangChain's tool-binding functionality.

A system prompt was defined to guide the agent in selecting the appropriate tool:

- Calculator for mathematical requests.
- Memory Search for previously stored user information.
- RAG Search for university-related questions.

An agent execution loop was implemented to process user requests, execute the selected tools, and return their results.

The implementation also includes instructions to use retrieved memory and university information without inventing unsupported details.

**Implementation file:** `Notebooks/Part-C/rag_agent.py`

### 7.7 Testing and Results

The agent was tested to verify the functionality of all three tools.

| Screenshot | Description |
|---|---|
| `01_rag_search_test.png` | Retrieving university information using the RAG search tool |
| `02_Calculator_Test.png` | Performing mathematical calculations |
| `03_Memory_Search_Test.png` | Retrieving previously stored user information |

**Evidence location:** `Screenshots/Part-C/`

### 7.8 Observations

- The agent can select different tools based on user instructions.
- The calculator tool performs mathematical calculations.
- The memory search tool retrieves information from the existing SQLite database.
- The RAG search tool retrieves university information using the Lab 05 Corrective RAG pipeline.
- Reusing the existing RAG implementation avoids duplicating the retrieval pipeline.
- Including source document names and page numbers helps identify the evidence used to generate university-related answers.

### 7.9 Learning Outcomes

Through this activity, I gained practical experience in integrating multiple tools into a single AI agent, reusing an existing RAG pipeline, retrieving stored information from SQLite, and developing an agent capable of handling different types of user requests.

---

## 8. Part D – Building a Google Calendar AI Agent

### 8.1 Introduction

This section extends the tool-using AI agent by integrating Google Calendar functionality.

The agent uses the Llama 3.2 (3B) model through Ollama and the LangChain framework. Google Calendar API is used to interact with the user's primary Google Calendar.

Two tools were implemented to allow the agent to create new calendar events and retrieve the user's schedule for the current day.

### 8.2 Google Calendar API and Authentication

The Google Calendar API was enabled through Google Cloud Console.

Google OAuth 2.0 authentication was configured using a Desktop OAuth client. The Google account was authorised to allow the application to access the primary calendar.

An API key was also created through Google Cloud Console as part of the API configuration.

The application uses OAuth credentials to authenticate calendar operations. The credentials and generated access token are stored locally.

**Local authentication files:**
- `credentials.json`
- `token.json`

These files are excluded from version control to protect sensitive authentication information.

### 8.3 Google Calendar Tools

Two tools were implemented using LangChain and the Google Calendar API.

| Tool | Functionality |
|---|---|
| Create Calendar Event (`create_calendar_event`) | Creates a new Google Calendar event using the event title, start date and time, end date and time, and an optional description. |
| Check Today's Schedule (`check_today_schedule`) | Retrieves events scheduled for the current day from the user's primary Google Calendar. |

Both tools use the `Asia/Colombo` time zone for calendar operations.

### 8.4 Create Calendar Event Tool

The `create_calendar_event` tool allows the agent to create new events in Google Calendar.

It accepts the following information:

- Event title
- Start date and time
- End date and time
- Optional event description

The tool validates the event time to ensure that the end time is after the start time. It then sends the event details to Google Calendar API and returns the creation result and event link.

### 8.5 Check Today's Schedule Tool

The `check_today_schedule` tool retrieves events from the user's primary Google Calendar.

It calculates the beginning and end of the current day using the Sri Lankan time zone and retrieves events within that period.

The tool returns the event titles, start times, and end times. If no events are scheduled, it returns an appropriate message.

### 8.6 Agent Execution

The Llama 3.2 (3B) model was connected to both Google Calendar tools using LangChain's tool-binding functionality.

A system prompt was defined to guide the agent in selecting the appropriate tool:

- Create Calendar Event for requests to add a new event.
- Check Today's Schedule for requests to view today's calendar.

An agent execution loop was implemented to process user requests, execute the selected tools, and return their results.

The system instructions also ensure that the agent does not claim an event was created unless the calendar tool confirms successful creation.

**Implementation file:** `Notebooks/Part-D/calendar_agent.py`

### 8.7 Testing and Results

The Google Calendar agent was tested to verify authentication, schedule retrieval, and event creation.

| Screenshot | Description |
|---|---|
| `01_Today_Schedule_Test.png` | Retrieving today's Google Calendar schedule |
| `02_Create_Event_Test.png` | Creating a new Google Calendar event |
| `03_Event_Description_Verification.png` | Verifying the created event details, where available |

The created event was also verified directly in Google Calendar.

**Evidence location:** `Screenshots/Part-D/`

### 8.8 Observations

- Google OAuth 2.0 provides authorised access to the user's Google Calendar.
- The agent can select the appropriate calendar tool based on the user's request.
- The schedule retrieval tool displays events for the current day.
- The event creation tool successfully adds new events to Google Calendar.
- Using the `Asia/Colombo` time zone supports correct local date and time handling.
- Integrating external APIs allows an AI agent to perform tasks beyond local Python operations.

### 8.9 Learning Outcomes

Through this activity, I gained practical experience in integrating Google Calendar API with an AI agent, configuring Google OAuth authentication, creating calendar event tools, retrieving schedule information, and connecting an LLM with an external service.

---

## 9. Part E – Building an Intelligent University Assistant Using n8n

### 9.1 Introduction

The final part focuses on building an intelligent university assistant using n8n, Ollama, and Google services.

The workflow uses an AI Agent connected to a locally hosted Llama 3.2 (3B) model through Ollama. The agent receives requests through the n8n chat interface, interprets the user's intent, and selects the appropriate connected tools.

The assistant integrates the existing Lab 05 RAG pipeline, Google Calendar, Google Sheets, Google Docs, and Gmail to support university-related information retrieval and workflow automation.

Unlike Parts A–D, the main implementation in this part is an n8n workflow rather than a standalone Python notebook.

### 9.2 Workflow Architecture

The workflow includes the following components:

| Component | Functionality |
|---|---|
| Chat Trigger | Receives requests through the n8n chat interface. |
| AI Agent | Understands user requests and selects the appropriate tools. |
| Ollama Chat Model | Provides the local LLM using Llama 3.2 (3B). |
| Simple Memory | Maintains conversational context within the configured session. |
| HTTP Request Tool | Connects the AI Agent to the Lab 05 RAG API. |
| Google Calendar – Get Many Events | Retrieves calendar events. |
| Google Calendar – Create Event | Creates events after explicit user approval through the configured review step. |
| Google Sheets – Get Row(s) | Retrieves student records from the Students sheet. |
| Google Sheets – Update Row | Updates a student record using `Student_ID` as the matching column. |
| Google Docs | Inserts the generated student report into the configured document. |
| Gmail | Sends email notifications through the connected Gmail account. |

### 9.3 n8n and Ollama Configuration

n8n was run locally using Docker. Ollama was used to provide the local language model.

The n8n workflow connects to the Ollama service using the Docker host address.

**Ollama model:** `llama3.2:3b`

**Ollama Base URL used by the n8n container:**

```text
http://host.docker.internal:11434
```

The workflow was published in n8n after configuration.

### 9.4 RAG Integration

The existing Corrective RAG pipeline developed in Lab 05 was reused rather than duplicated.

A FastAPI application exposes the RAG functionality through the `rag_api.py` endpoint. The n8n AI Agent calls the API through an HTTP Request tool.

The API endpoint used by the n8n container is:

```text
http://host.docker.internal:8000/ask
```

The HTTP Request tool sends the user's university-related question to the RAG API. The assistant uses the retrieved response as the evidence for answering questions about university information, academic documents, modules, assignments, and practical requirements.

**Reused Lab 05 files:**
- `Lab-05-RAG-Pipeline/rag_api.py`
- `Lab-05-RAG-Pipeline/Scripts/rag_pipeline.py`

The RAG API must be running for this integration to work.

### 9.5 Google Calendar Integration

Google Calendar tools were connected to the AI Agent.

The workflow supports:

- Retrieving calendar events.
- Creating a new calendar event after collecting the required event details.
- Showing the event details to the user and requesting approval before creation.

A Chat Human Review step was configured so that the event creation operation requires explicit user approval.

The workflow uses the Sri Lankan time zone (`Asia/Colombo`) when interpreting dates and times.

### 9.6 Google Sheets Integration

A Google Sheets document containing fictional demonstration student records was connected to the AI Agent.

The `Students` worksheet contains the student record fields:

- `Student_ID`
- `Student_Name`
- `Email`
- `Course`
- `Status`

Two Google Sheets operations were configured:

**Get Row(s)**

Retrieves student records from the configured Google Sheets document and `Students` worksheet.

**Update Row**

Updates a selected student record by matching the `Student_ID` column. The test operation updated the status of a selected demonstration student record.

The demonstration dataset is also included in the project under:

`Datasets/NSBM_Demo_Student_Records_Lab06.xlsx`

The dataset contains fictional student information created for practical testing.

### 9.7 Google Docs Report Generation

The Google Docs tool was configured to insert a generated student records report into an existing document.

**Configured document title:**

`NSBM University Student Records and Academic Information Report`

The assistant retrieves the student records from Google Sheets, analyses the returned records, calculates the total number of students and status counts, and prepares the report content.

The report is designed to include:

- Report title.
- Total number of student records.
- Counts for Active, On Leave, and Completed statuses.
- Student ID, student name, course, email, and status for each returned record.

The workflow uses the Google Docs tool to insert the generated report into the configured document.

### 9.8 Gmail Notification

The Gmail tool was connected to the AI Agent using the configured Google account.

The workflow can send an email notification after the report generation process. The notification includes a report summary and the Google Docs document link when available.

The workflow instructions require the assistant to confirm the recipient, subject, and message before sending an email.

A test email was sent successfully to verify the Gmail integration.

### 9.9 Testing and Results

The n8n workflow was tested through its chat interface. The following integrations were tested:

| Test | Description |
|---|---|
| Calendar Approval Test | Verified calendar event creation after explicit approval. |
| RAG API Integration Test | Verified retrieval of university information through the Lab 05 RAG API. |
| Google Sheets Read Test | Retrieved student records from the configured Students worksheet. |
| Google Sheets Update Test | Updated a student record using `Student_ID` as the matching column. |
| Google Docs Report Test | Inserted the generated student records report into the existing Google Docs document. |
| Gmail Test | Sent a test email using the connected Gmail account. |
| End-to-End Test | Tested the report workflow using Google Sheets, Google Docs, and Gmail. |

**Evidence location:** `Screenshots/Part-E/`

### 9.10 Observations

- n8n provides a visual environment for building and managing automated AI workflows.
- Ollama allows the workflow to use a locally hosted LLM.
- The AI Agent can select connected tools based on the user's request.
- The existing Lab 05 RAG pipeline can be reused through an API endpoint.
- Google Calendar integration supports schedule retrieval and approval-based event creation.
- Google Sheets enables student record retrieval and updates.
- Google Docs supports automated report insertion.
- Gmail supports email notifications.
- Combining these services allows the assistant to perform multi-step university-related tasks.

### 9.11 Learning Outcomes

Through this activity, I gained practical experience in building an AI Agent workflow using n8n, connecting a locally hosted LLM, integrating an existing RAG API, configuring Google service integrations, implementing approval-based actions, and automating student record and report workflows.

**Workflow export:** `Notebooks/Part-E/n8n_workflow.json`

---

## 10. Installation and Setup

### 10.1 Prerequisites

- Python installed on Windows.
- Ollama installed and running.
- Llama 3.2 (3B) model downloaded.
- Required Python packages installed.
- Lab 05 RAG project available for Parts C and E.
- Docker Desktop installed and running.
- n8n Docker container configured.
- Google API and OAuth authentication configured for the Google services used in the practical.
- An n8n workflow export available for Part E.

### 10.2 Install Python Dependencies

Navigate to the Lab 06 project directory, activate the virtual environment, and install the required packages:

```bash
python -m pip install -r requirements.txt
```

### 10.3 Ollama Setup

Ensure that Ollama is installed and running.

Check that the required model is available:

```bash
ollama list
```

If the model has not been downloaded, run:

```bash
ollama pull llama3.2:3b
```

### 10.4 Google Calendar Authentication for Part D

For the standalone Python implementation in Part D:

1. Enable the Google Calendar API in Google Cloud Console.
2. Configure Google OAuth authentication.
3. Create a Desktop OAuth client.
4. Download the OAuth client credentials file.
5. Place the downloaded file in the Lab 06 project root and name it `credentials.json`.
6. Run the calendar agent and complete the Google account authorisation process.

The application generates `token.json` after successful authorisation. Both authentication files must remain local and must not be uploaded to GitHub.

### 10.5 Start n8n for Part E

Start the existing n8n Docker container:

```bash
docker start n8n
```

Open the n8n interface:

```text
http://localhost:5678
```

If the n8n container has not been created before, create it using the Docker command configured for the practical. Do not create a second container with the same name if the existing `n8n` container is already available.

### 10.6 Start the Lab 05 RAG API for Part E

The RAG API is part of the Lab 05 project and must be started from that project's root directory.

Activate the Lab 05 virtual environment:

```powershell
.\rag_env\Scripts\Activate.ps1
```

Start the API:

```bash
python -m uvicorn rag_api:app --host 0.0.0.0 --port 8000
```

The API documentation can be checked at:

```text
http://localhost:8000/docs
```

The n8n Docker container accesses the API through:

```text
http://host.docker.internal:8000/ask
```

Keep the API terminal running while testing RAG functionality in n8n.

---

## 11. How to Run the Project

All Python commands below should be executed from the `Lab-06-AI-Agents` project directory after activating the Lab 06 virtual environment.

### 11.1 Run Part A

**Calculator Agent**

```bash
python .\Notebooks\Part-A\calculator_agent.py
```

**Multiple-Tool Agent**

```bash
python .\Notebooks\Part-A\multitool_agent.py
```

### 11.2 Run Part B

**Memory-Enabled Agent**

```bash
python .\Notebooks\Part-B\memory_agent.py
```

### 11.3 Run Part C

Ensure that the Lab 05 project and its required dependencies are available.

**RAG-Powered AI Agent**

```bash
python .\Notebooks\Part-C\rag_agent.py
```

The agent can then be tested using mathematical questions, requests about previously stored information, and questions about university documents.

### 11.4 Run Part D

Ensure that Google OAuth authentication has been configured and that `credentials.json` is available locally in the Lab 06 project root.

**Google Calendar Agent**

```bash
python .\Notebooks\Part-D\calendar_agent.py
```

The agent can then be tested with requests to create calendar events and check today's schedule.

### 11.5 Run Part E

Part E is executed through n8n rather than a Python script.

1. Start Ollama.
2. Start the n8n Docker container.
3. Start the Lab 05 RAG API when RAG functionality is required.
4. Open `http://localhost:5678`.
5. Open the Part E workflow in n8n.
6. If importing the workflow into another n8n instance, use the exported `Notebooks/Part-E/n8n_workflow.json` file.
7. Configure the required credentials in the target n8n instance.
8. Open the n8n chat interface and submit a request.

**Workflow export:** `Notebooks/Part-E/n8n_workflow.json`

**Note:** The workflow JSON stores workflow configuration, but it does not replace the required Google account authentication. Credentials must be configured separately in n8n.

---

## 12. Testing and Evidence

Screenshots for each part are stored in the corresponding subfolder under `Screenshots/`.

| Part | Evidence |
|---|---|
| Part A | Calculator, date and time, Notepad, file search, file creation, and system information tests |
| Part B | Save memory, retrieve memory, calculator, and SQLite verification tests |
| Part C | RAG search, calculator, and memory search tests |
| Part D | Today's schedule, event creation, and event verification tests |
| Part E | Calendar approval, RAG API, Google Sheets read and update, Google Docs report, Gmail, and end-to-end workflow tests |

Before submission, confirm that each screenshot referenced in this README exists in the repository.

---

## 13. Overall Learning Outcomes

Through this laboratory, I gained practical experience in:

- Developing tool-using AI agents with Python and LangChain.
- Connecting a locally hosted LLM using Ollama.
- Implementing calculator and multiple-tool agents.
- Creating persistent memory using SQLite.
- Integrating an existing RAG pipeline into an AI agent.
- Connecting AI agents to Google Calendar using OAuth authentication.
- Building visual AI Agent workflows using n8n.
- Connecting an AI Agent to Google Sheets, Google Docs, and Gmail.
- Using APIs to connect independent applications and services.
- Implementing approval-based actions for calendar event creation.
- Automating multi-step tasks using an AI Agent.

## 14. Conclusion

This laboratory demonstrated how AI agents can be developed to perform tasks beyond text generation by selecting and executing external tools.

The practical implementations covered calculator operations, multiple-tool execution, persistent memory, RAG-based information retrieval, Google Calendar integration, and workflow automation using n8n.

The final university assistant combines a locally hosted LLM with retrieval, memory, and Google services to support university-related information retrieval, student record management, report generation, calendar operations, and email notifications.

---

## 15. Security and Repository Notes

The following information must not be committed to a public GitHub repository:

- Google OAuth client secrets.
- OAuth access and refresh tokens.
- API keys.
- Passwords.
- Private student information.
- Other confidential account or connection details.

Keep local authentication files such as `credentials.json` and `token.json` excluded through `.gitignore`.

Before committing the n8n workflow export:

1. Inspect `n8n_workflow.json`.
2. Remove any embedded credentials, tokens, API keys, or personal information.
3. Confirm that the exported workflow does not expose private connection details.
4. Remember that importing the workflow into another n8n instance may require setting up credentials again.

The student dataset included in this project is a fictional demonstration dataset created for practical testing. Do not replace it with real student records in a public repository.
