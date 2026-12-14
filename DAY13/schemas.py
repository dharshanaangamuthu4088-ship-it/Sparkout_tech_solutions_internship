
from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=1000)


class NoteUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=1000)


class NoteOut(BaseModel):
    id: int
    title: str
    content: str
    created_at: str


class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=50)
    message: str = Field(min_length=1, max_length=500)


class ChatMessageOut(BaseModel):
    id: int
    role: str
    content: str
    created_at: str


class ChatResponse(BaseModel):
    reply: str
    history: list[ChatMessageOut]
