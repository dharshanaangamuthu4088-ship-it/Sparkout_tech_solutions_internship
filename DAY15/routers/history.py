
from fastapi import APIRouter
from db import get_all_chats

router = APIRouter(prefix="/history", tags=["Chat History"])


@router.get("/")
def get_chat_history():
    chats = get_all_chats()

    history = []

    for chat in chats:
        history.append({
            "id": chat["id"],
            "question": chat["question"],
            "answer": chat["answer"],
            "sources": chat["sources"].split(","),
            "created_at": chat["created_at"]
        })

    return {
        "total_conversations": len(history),
        "history": history
    }
