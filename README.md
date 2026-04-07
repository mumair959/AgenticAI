# Agentic AI Local Project
---

## Overview
This project demonstrates a basic Agentic AI system using a local LLM (Ollama).

The agent:
- Understands user input
- Decides which tool to use
- Executes the tool
- Returns the result

---

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv myenv
```

### 2. Activate Virtual Environment
**Windows:**
```bash
myenv\Scripts\activate
```

**Linux/Mac:**
```bash
source myenv/bin/activate
```

**Upgrade pip:**
```bash
myenv\Scripts\python.exe -m pip install --upgrade pip
```

### 3. Install Ollama

Download from:
https://ollama.com

Or Linux:

curl -fsSL https://ollama.com/install.sh | sh

---

### 4. Pull Model

ollama pull llama3.2:1b

---

### 5. Install Python Dependencies

pip install -r requirements.txt

---

### 6. Run FastAPI Server

uvicorn app:app --reload

---

## API Usage

### Endpoint
POST /agent

### Request Body

{
  "query": "Extract skills from: We need a Laravel and React developer with SQL"
}

---

## Example Queries

- Summarize this paragraph...
- Extract skills from job description...
- Convert this text into bullet points...

---

## How It Works

1. User sends query
2. LLM decides tool
3. Tool executes
4. Response returned

---

## Limitations

- Small model (llama3.2:1b) may make mistakes
- Tool selection is prompt-based

---

## Future Improvements

- Add memory
- Multi-step reasoning
- RAG integration