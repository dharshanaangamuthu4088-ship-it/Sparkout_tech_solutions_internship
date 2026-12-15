
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from schemas import QuestionRequest, AnswerResponse
from services.rag_service import ask_question


# Project folder path
BASE_DIR = Path(__file__).resolve().parent


# Initialize FastAPI
app = FastAPI(
    title="Document Q&A Chatbot",
    description="A RAG-based chatbot that answers questions from documents.",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Document Q&A Chatbot API is running!"
    }


# Frontend endpoint
@app.get("/ui")
def get_frontend():

    return FileResponse(BASE_DIR / "static" / "index.html")


# RAG question-answer endpoint
@app.post("/ask", response_model=AnswerResponse)
def ask(request: QuestionRequest):

    try:

        result = ask_question(request.question)

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
