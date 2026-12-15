
from fastapi import APIRouter

from schemas import PredictionRequest, PredictionResponse
from services.ml import predict_score

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"]
)


@router.post("/", response_model=PredictionResponse)
def predict(request: PredictionRequest):

    score = predict_score(request.study_hours)

    return {
        "study_hours": request.study_hours,
        "predicted_score": score
    }
