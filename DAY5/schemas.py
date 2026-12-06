
from pydantic import BaseModel


class Student(BaseModel):
    id: int
    dept: str
    gender: str
    math_score: float
    reading_score: float
    writing_score: float
    total_score: float
    average_score: float


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str
