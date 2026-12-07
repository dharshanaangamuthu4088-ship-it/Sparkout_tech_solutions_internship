
from fastapi import APIRouter, Depends, HTTPException, status

from schemas import ChatRequest, ChatResponse
from dependencies import get_bot_name

router = APIRouter()

# In-memory session storage
sessions: dict[str, list[str]] = {}


def generate_reply(message: str, bot_name: str) -> str:

    message = message.lower().strip()

    if message in ["hi", "hello", "hey"]:
        return f"Hello! I am {bot_name}. How can I help you?"

    elif "your name" in message:
        return f"My name is {bot_name}."

    elif "how are you" in message:
        return "I am doing great! Thank you."

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand your message."


@router.post(
    "/chat",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK
)
async def chat(
    request: ChatRequest,
    bot_name: str = Depends(get_bot_name)
):

    session_id = request.session_id
    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    if session_id not in sessions:
        sessions[session_id] = []

    reply = generate_reply(message, bot_name)

    sessions[session_id].append(f"You: {message}")
    sessions[session_id].append(f"{bot_name}: {reply}")

    return {
        "reply": reply,
        "history": sessions[session_id]
    }


@router.get("/history/{session_id}")
def get_history(session_id: str):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    return {
        "session_id": session_id,
        "history": sessions[session_id]
    }


@router.delete("/history/{session_id}")
def delete_history(session_id: str):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    del sessions[session_id]

    return {
        "message": "Chat history deleted successfully",
        "session_id": session_id
    }
