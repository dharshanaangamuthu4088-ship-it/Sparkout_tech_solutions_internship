
from contextlib import asynccontextmanager
from pathlib import Path
import re
import joblib

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

# Model file location
MODEL_PATH = Path(__file__).parent / "models" / "spam_model.joblib"

# Stop words (keep negation words)
stop_words = set(ENGLISH_STOP_WORDS) - {"not", "no", "nor"}


# Text cleaning
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# Stop-word removal
def remove_stopwords(text):
    words = text.split()
    filtered_words = []

    for word in words:
        if word not in stop_words:
            filtered_words.append(word)

    return " ".join(filtered_words)


# Request validation
class TextInput(BaseModel):
    message: str = Field(min_length=1)


# Load model when application starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    if not MODEL_PATH.exists():
        raise RuntimeError(f"Model not found: {MODEL_PATH}")

    app.state.model = joblib.load(MODEL_PATH)
    yield
    app.state.model = None


app = FastAPI(
    title="SMS Spam Classification API",
    description="Classifies text messages as spam or ham",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {"message": "SMS Spam Classification API is running"}


@app.get("/health")
def health(request: Request):
    if request.app.state.model is None:
        raise HTTPException(status_code=503, detail="Model not available")

    return {"status": "healthy"}


@app.post("/classify-text")
def classify_text(data: TextInput, request: Request):
    model = request.app.state.model

    cleaned = clean_text(data.message)
    processed = remove_stopwords(cleaned)

    prediction = model.predict([processed])[0]
    probabilities = model.predict_proba([processed])[0]

    spam_index = list(model.classes_).index("spam")
    spam_probability = float(probabilities[spam_index])

    return {
        "message": data.message,
        "prediction": str(prediction),
        "spam_probability": round(spam_probability, 4),
        "model_version": "1.0.0"
    }
