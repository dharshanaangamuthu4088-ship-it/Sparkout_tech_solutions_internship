
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(
        min_length=1,
        max_length=50
    )

    message: str = Field(
        min_length=1,
        max_length=500
    )


class ChatResponse(BaseModel):
    reply: str
    history: list[str]


class StudentIn(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=50
    )

    department: str = Field(
        min_length=2,
        max_length=30
    )

    marks: float = Field(
        default=0,
        ge=0,
        le=100
    )


class StudentOut(BaseModel):
    name: str
    department: str
    marks: float
