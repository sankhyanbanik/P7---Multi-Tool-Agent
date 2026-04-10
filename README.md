# 🤖 Multi-Tool Agentic AI System (Production-Ready)

A **production-grade Agentic AI system** built using modern LangChain, FastAPI, and Streamlit.
This project demonstrates how to design and deploy a **tool-using AI agent** with real-world architecture, modular design, and scalable backend.

---

## 🚀 Overview

This system implements a **Tool-Using Agent** that can:

* 🌐 Retrieve real-time information from the web
* 🧮 Perform mathematical calculations
* ⏰ Handle time/date queries
* 📚 Answer general knowledge questions
* 🛡️ Apply guardrails for safety and validation

---

## 🧠 Architecture

```
User (Streamlit UI)
        ↓
FastAPI API Layer
        ↓
Guardrail Service
        ↓
Agent Service (Reasoning Engine)
        ↓
Tool Registry
        ↓
----------------------------------------
| Tavily | Calculator | DateTime | LLM |
----------------------------------------
        ↓
Structured Response
        ↓
UI Rendering
```

---

## ⚙️ Tech Stack

### 🧠 AI & Agent Framework

* LangChain (modern agent API)
* Ollama (local LLM runtime)
* Qwen2.5 (LLM model)

### ⚡ Backend

* FastAPI
* Pydantic (validation)
* Python logging

### 🎨 Frontend

* Streamlit

### 🔌 Tools

* Tavily API (web search)
* Custom calculator tool
* DateTime utility
* Knowledge fallback (LLM)

---

## 📁 Project Structure

```
multi_tool_agent/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── logging.py
│   │
│   ├── services/
│   │   ├── agent_service.py
│   │   ├── llm_service.py
│   │   └── guardrail_service.py
│   │
│   ├── tools/
│   │   ├── tavily_tool.py
│   │   ├── calculator_tool.py
│   │   ├── datetime_tool.py
│   │   ├── knowledge_tool.py
│   │   └── tool_registry.py
│   │
│   ├── schemas/
│   │   └── request_models.py
│
├── ui/
│   └── streamlit_app.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/multi-tool-agent.git
cd multi-tool-agent
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Setup Environment Variables

Create a `.env` file:

```
LLM_MODEL=qwen2.5
LLM_PROVIDER=ollama
TAVILY_API_KEY=your_api_key_here
```

---

### 5️⃣ Setup Ollama

Install Ollama and run:

```
ollama pull qwen2.5
```

Ensure Ollama is running:

```
ollama serve
```

---

## ▶️ Running the Application

---

### 🔹 Start Backend (FastAPI)

```
python -m uvicorn main:app --reload
```

Access API docs:

```
http://127.0.0.1:8000/docs
```

---

### 🔹 Start Frontend (Streamlit)

```
python -m streamlit run ui/streamlit_app.py
```

Access UI:

```
http://localhost:8501
```

---

## 🧪 Example Queries

* `What is 25 * 40?`
* `What is the latest news on AI?`
* `What is the current date and time?`
* `Is India's GDP growing rapidly?`

---

## 🔍 Key Features

### ✅ Agentic Reasoning

* Dynamic tool selection using LLM reasoning

### ✅ Multi-Tool Integration

* Tavily (search)
* Calculator (math)
* DateTime (temporal queries)
* Knowledge fallback (LLM)

### ✅ Guardrails

* Input validation
* Prompt injection detection
* Output sanitization

### ✅ Direct Routing Optimization

* Fast-path execution for common queries

### ✅ Structured Output

```json
{
  "query": "...",
  "answer": "...",
  "tools_used": [],
  "confidence": "high"
}
```

### ✅ Modular Architecture

* Clean separation of concerns
* Scalable and maintainable design

---

## 📈 Production Highlights

* Centralized LLM service
* Config-driven architecture
* API validation using Pydantic
* Logging and error handling
* Tool registry pattern
* Stateless API design
* UI decoupled from backend

---

## 🚀 Future Improvements

* LangGraph integration for workflow control
* Multi-agent system support
* Streaming responses
* Authentication & rate limiting
* Vector database integration (RAG)
* Observability (LangSmith)

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork and improve.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👤 Author

**Sankhayan Banik**
AI/ML Engineer | Generative AI | Agentic Systems

---

## ⭐ If you found this useful

Give this repository a ⭐ and share it!
