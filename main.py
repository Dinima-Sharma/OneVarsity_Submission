# main.py
from fastapi import FastAPI
from services.summarizer import router as summarizer_router
from services.qa import router as qa_router
from services.learning_path import router as lp_router

app = FastAPI(title="AI Microservices (Assignment 1)")

# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}

# Include routers from the services
app.include_router(summarizer_router, prefix="/summarizer", tags=["Summarizer"])
app.include_router(qa_router, prefix="/qa", tags=["Q&A"])
app.include_router(lp_router, prefix="/learning-path", tags=["Learning Path"])
