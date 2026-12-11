
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException, Request
from sklearn.pipeline import Pipeline

from schemas import IrisInput


# Model file location
MODEL_PATH = Path(__file__).with_name("model.joblib")


# Load model when application starts
@asynccontextmanager
async def lifespan(app: FastAPI):

    if not MODEL_PATH.exists():
        raise RuntimeError("model.joblib not found!")

    loaded_model = joblib.load(MODEL_PATH)

    # Preserve the trained model and wrap it in a Pipeline
    if isinstance(loaded_model, Pipeline):
        app.state.model = loaded_model
    else:
        app.state.model = Pipeline([
            ("model", loaded_model)
        ])

    yield

    app.state.model = None


# Create FastAPI application
app = FastAPI(
    title="Iris Flower Prediction API",
    description="Predict Iris flower species using Machine Learning",
    version="1.0.0",
    lifespan=lifespan
)


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Iris Flower Prediction API is running"
    }


# Health endpoint
@app.get("/health")
def health(request: Request):

    if request.app.state.model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not available"
        )

    return {
        "status": "healthy",
        "model_version": "1.0.0"
    }


# Prediction endpoint
@app.post("/predict")
def predict(data: IrisInput, request: Request):

    model = request.app.state.model

    # Convert input into DataFrame
    input_data = pd.DataFrame(
        [[
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]],
        columns=[
            "sepal length (cm)",
            "sepal width (cm)",
            "petal length (cm)",
            "petal width (cm)"
        ]
    )

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Get prediction probabilities
    probabilities = model.predict_proba(input_data)[0]

    confidence = float(probabilities.max())

    return {
        "prediction": str(prediction),
        "confidence": round(confidence, 4),
        "model_version": "1.0.0"
    }
