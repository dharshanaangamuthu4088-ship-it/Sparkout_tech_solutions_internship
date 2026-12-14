
import logging
import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse

from database import get_db
from schemas import ChatRequest, ChatResponse, ChatMessageOut
from config import GEMINI_API_KEY
from llm_service import (
    generate_reply as generate_llm_reply,
    generate_stream
)


router = APIRouter(prefix="/chat", tags=["Chat"])

logger = logging.getLogger(__name__)


# Rule-based fallback
def fallback_reply(message: str) -> str:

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
        return (
            "I am currently using basic mode. "
            "Please try again later."
        )


# Retrieve latest 10 messages for a session
def get_recent_messages(db, session_id):

    rows = db.execute(
        """
        SELECT role, content
        FROM messages
        WHERE session_id = ?
        ORDER BY id DESC
        LIMIT 10
        """,
        (session_id,)
    ).fetchall()

    return [
        dict(row)
        for row in reversed(rows)
    ]


# Normal chat endpoint
@router.post("/", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    db: sqlite3.Connection = Depends(get_db)
):

    db.execute(
        """
        INSERT INTO messages (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (request.session_id, "user", request.message)
    )

    db.commit()

    conversation = get_recent_messages(
        db,
        request.session_id
    )

    try:

        if GEMINI_API_KEY:
            reply = generate_llm_reply(conversation)
        else:
            reply = fallback_reply(request.message)

    except Exception:

        logger.exception("Gemini API request failed")

        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable."
        )

    db.execute(
        """
        INSERT INTO messages (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (request.session_id, "assistant", reply)
    )

    db.commit()

    logger.info(
        "Chat messages stored for session %s",
        request.session_id
    )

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


# Streaming chat endpoint
@router.post("/stream")
def chat_stream(
    request: ChatRequest,
    db: sqlite3.Connection = Depends(get_db)
):

    db.execute(
        """
        INSERT INTO messages (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (request.session_id, "user", request.message)
    )

    db.commit()

    conversation = get_recent_messages(
        db,
        request.session_id
    )

    def response_generator():

        complete_reply = ""

        try:

            if GEMINI_API_KEY:

                for chunk in generate_stream(conversation):
                    complete_reply += chunk
                    yield chunk

            else:

                complete_reply = fallback_reply(
                    request.message
                )

                yield complete_reply

        except Exception:

            logger.exception("Streaming response failed")

            if not complete_reply:

                complete_reply = fallback_reply(
                    request.message
                )

                yield (
                    "\n\nGREETZY AI (Basic Mode): "
                    + complete_reply
                )

            else:

                yield (
                    "\n\n[AI_ERROR] "
                    "The response was interrupted."
                )

        finally:

            if complete_reply:

                db.execute(
                    """
                    INSERT INTO messages
                    (session_id, role, content)
                    VALUES (?, ?, ?)
                    """,
                    (
                        request.session_id,
                        "assistant",
                        complete_reply
                    )
                )

                db.commit()

                logger.info(
                    "Streaming response saved for session %s",
                    request.session_id
                )

    return StreamingResponse(
        response_generator(),
        media_type="text/plain"
    )


# Retrieve stored chat history
@router.get(
    "/history/{session_id}",
    response_model=list[ChatMessageOut]
)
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
