
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sys
from pathlib import Path

# Add the Scripts folder to the Python path
PROJECT_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = PROJECT_DIR / "Scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from rag_pipeline import ask_university

app = FastAPI(
    title="NSBM University RAG API",
    description="API for the Lab 05 Corrective RAG pipeline",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "NSBM University RAG API is running"
    }


@app.post("/ask")
def ask(request: QuestionRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        result = ask_university(question)
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"RAG pipeline error: {str(error)}"
        )
