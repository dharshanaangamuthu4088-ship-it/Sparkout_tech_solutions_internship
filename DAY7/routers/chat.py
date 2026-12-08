
import logging
import sqlite3

from fastapi import APIRouter, Depends, HTTPException

from database import get_db
from schemas import ChatRequest, ChatResponse, ChatMessageOut

router = APIRouter(prefix="/chat", tags=["Chat"])

logger = logging.getLogger(__name__)


def generate_reply(message: str) -> str:

    message = message.lower().strip()

    if message in ["hi", "hello", "hey"]:
        return "Hello! I am GREETZY AI. How can I help you?"

    elif "your name" in message:
        return "My name is GREETZY AI."

    elif "how are you" in message:
        return "I am doing great! Thank you."

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand your message."


# Store user message and bot reply
@router.post("/", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    db: sqlite3.Connection = Depends(get_db)
):

    reply = generate_reply(request.message)

    db.execute(
        """
        INSERT INTO messages (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (request.session_id, "user", request.message)
    )

    db.execute(
        """
        INSERT INTO messages (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (request.session_id, "assistant", reply)
    )

    db.commit()

    logger.info("Chat messages stored for session %s", request.session_id)

    rows = db.execute(
        """
        SELECT id, role, content, created_at
        FROM messages
        WHERE session_id = ?
        ORDER BY id
        """,
        (request.session_id,)
    ).fetchall()

    history = [dict(row) for row in rows]

    return {
        "reply": reply,
        "history": history
    }


# Retrieve stored chat history
@router.get("/history/{session_id}", response_model=list[ChatMessageOut])
def get_chat_history(
    session_id: str,
    db: sqlite3.Connection = Depends(get_db)
):

    rows = db.execute(
        """
        SELECT id, role, content, created_at
        FROM messages
        WHERE session_id = ?
        ORDER BY id
        """,
        (session_id,)
    ).fetchall()

    if not rows:
        raise HTTPException(
            status_code=404,
            detail="Chat history not found"
        )

    return [dict(row) for row in rows]
