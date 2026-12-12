# 🤖 MCP-Based AI Business Assistant

An AI-powered Business Assistant built using **Python, Google Gemini AI, and Model Context Protocol (MCP)**. It allows users to interact with business documents, retrieve project and task information, and create tasks through natural language conversations.

The application integrates Gemini AI with MCP tools and implements a Human-in-the-Loop approval mechanism to ensure that task creation happens only after explicit user confirmation.

## 🚀 Features

- **AI-Powered Business Assistant:** Interact with business data using natural language through Google Gemini.
- **Business Document Search:** Search internal business documents and retrieve relevant information.
- **Project and Task Lookup:** Retrieve project details and task information using natural language queries.
- **AI Tool Calling:** Gemini automatically selects and executes relevant MCP tools.
- **Human-in-the-Loop Approval:** Requires explicit user approval before creating tasks.
- **Task Management:** Create and store tasks in a JSON database.
- **Approval and Rejection:** Approved tasks are saved; rejected tasks are not created.
- **Modular Architecture:** Separate MCP server, client, and business logic modules.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Google Gemini API | AI reasoning and natural language understanding |
| Model Context Protocol (MCP) | AI-to-tool communication |
| Pydantic | Structured data validation |
| Asyncio | Asynchronous execution |
| JSON | Business data storage |
| python-dotenv | Environment variable management |

## 🏗️ Architecture

```text
                 User
                   |
                   v
             Gemini AI
                   |
                   v
               MCP Client
                   |
                   v
               MCP Server
                   |
        +----------+----------+
        |          |          |
        v          v          v
    Document   Project/Task   Create
     Search      Lookup       Task
                               |
                               v
                        Human Approval
                          /        \
                       Yes          No
                        |            |
                        v            v
                   Save Task      Reject
                        |
                        v
                   tasks.json
```

## 📁 Project Structure

```text
MCP-Business-Assistant/
│
├── server.py
├── client.py
├── ai_client.py
├── test_gemini.py
├── requirements.txt
├── .env
├── .gitignore
│
├── data/
│   ├── documents.json
│   ├── projects.json
│   └── tasks.json
│
├── tools/
│   ├── document_search.py
│   ├── project_lookup.py
│   └── task_management.py
│
├── security/
│   └── approval.py
│
└── tests/
    ├── test_tools.py
    └── test_project_lookup.py
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ankit2236/MCP-Based-AI-Business-Assistant.git

cd MCP-Based-AI-Business-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 5. Run the AI Business Assistant

```bash
python ai_client.py
```

The application connects to the MCP server and Gemini AI and starts an interactive business assistant.

## 💬 Example Use Cases

### 1. Business Document Search

**User:**
```text
Payment deducted but order is pending. What should I do?
```

**Assistant:**
- Verify the transaction ID.
- Check the payment gateway status.
- Allow up to 30 minutes for status synchronization.

### 2. Project and Task Lookup

**User:**
```text
Find details of TASK-005.
```

The assistant retrieves the task name, project ID, description, status, assignee, and priority.

### 3. Task Creation with Human Approval

**User:**
```text
Create a task in project PROJ-001 with task name Build Dashboard UI, description Develop a dashboard interface using React, assigned to Frontend Developer, and priority High.
```

The assistant presents the proposed task details and requests approval.

- **Yes:** Creates and saves the task.
- **No:** Rejects the request without creating the task.

## 🧪 Testing

Run the document search test:

```bash
python -m tests.test_tools
```

Run the project and task lookup test:

```bash
python -m tests.test_project_lookup
```

Test the Gemini API connection:

```bash
python test_gemini.py
```

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded through `.gitignore`.
- Task creation requires explicit human approval.
- Rejected task requests do not create records.

## 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Generative AI and LLM integration
- Model Context Protocol (MCP)
- MCP client-server architecture
- AI tool calling
- Human-in-the-Loop workflows
- Asynchronous Python programming
- Structured data validation
- AI-powered business automation

## 👨‍💻 Author

**Ankit Kumar**

GitHub: https://github.com/Ankit2236

---

⭐ If you find this project useful, consider giving it a star!
