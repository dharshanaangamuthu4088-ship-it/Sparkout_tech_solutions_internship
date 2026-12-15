
from fastapi import APIRouter

from schemas import ChatRequest, ChatResponse
from services.rag_service import ask_question
from db import save_chat

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):

    result = ask_question(request.message)

    save_chat(
        request.message,
        result["answer"],
        result["sources"]
    )

    return {
        "message": request.message,
        "answer": result["answer"],
        "sources": result["sources"]
    }
