AI Microservices with Flowise + LangChain:

Overview

This project demonstrates modular AI microservices using FastAPI, LangChain, and Ollama (Mistral LLM).
It includes three AI services:

1. Text Summarization – Generate short or detailed summaries of text or documents.
2. Q&A over Documents – Answer questions based on uploaded documents or text.
3. Dynamic Learning Path Suggestion – Suggest a personalized learning path for a goal/topic.
A Streamlit UI is included for easy interaction with all services.

Project Structure:
assignment1/
 ├── services/
 │    ├── summarizer.py       # Text summarization API
 │    ├── qa.py               # Q&A API
 │    ├── learning_path.py    # Learning path API
 ├── main.py                  # FastAPI app that includes all routers
 ├── ui.py                    # Streamlit frontend
 ├── requirements.txt         # Dependencies
 ├── README.md

Setup & Installation:

1. Clone the repo

git clone <your_repo_url>
cd assignment1


2. Create a virtual environment

python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows


3. Install dependencies

pip install -r requirements.txt


4. Pull the Mistral LLM (via Ollama)

ollama pull mistral

Running the Backend
uvicorn main:app --reload


FastAPI runs at http://127.0.0.1:8000

Health check endpoint: GET /health → returns {"status":"ok"}

API Endpoints
1. Text Summarization

Endpoint: POST /summarizer/summarize

Request:

{
  "text": "Your text or document content here"
}

Response:

{
  "summary": "Generated summary here"
}

2. Q&A over Documents

Endpoint: POST /qa/qa

Request:

{
  "context": "Document or text content here",
  "question": "Your question here"
}


Response:

{
  "answer": "Answer generated based on context"
}

3. Dynamic Learning Path Suggestion

Endpoint: POST /learning-path/learning-path

Request:

{
  "goal": "Learn Python",
  "current_level": "beginner"
}


Response:

{
  "topic": "Learn Python",
  "path": "- Step 1: ...\n- Step 2: ..."
}

Running the Frontend (Streamlit UI)
streamlit run ui.py


Supports all three services in one interface.
Allows text input or file upload (.txt, .pdf, .docx) for Summarizer and Q&A.
Outputs for each service persist when running other services.
Summarization can be short/detailed based on user preference.

Dependencies

FastAPI
Uvicorn
Streamlit
Requests
LangChain
Ollama
pdfplumber
python-docx

Install via:
pip install -r requirements.txt


Notes:
Backend and frontend must run simultaneously for the UI to work.
Ensure the Mistral model is installed locally via Ollama.
API is modular; you can include/exclude any service by adjusting main.py.