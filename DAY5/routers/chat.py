
from fastapi import APIRouter

from schemas import ChatRequest, ChatResponse
from services.chatbot_service import get_reply

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    reply = get_reply(request.message)

    return {"reply": reply}
