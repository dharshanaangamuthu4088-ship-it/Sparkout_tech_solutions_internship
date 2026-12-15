
from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    study_hours: float = Field(ge=0, le=24)


class PredictionResponse(BaseModel):
    study_hours: float
    predicted_score: float


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


class ChatResponse(BaseModel):
    message: str
    answer: str
    sources: list[str]
