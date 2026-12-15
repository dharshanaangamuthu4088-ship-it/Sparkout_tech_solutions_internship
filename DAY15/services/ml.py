
import joblib
from pathlib import Path
import pandas as pd

# Get the saved model path
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "linear_regression_model.joblib"

# Load model once
model = joblib.load(MODEL_PATH)


def predict_score(study_hours: float) -> float:
    input_data = pd.DataFrame({
        "study_hours": [study_hours]
    })

    prediction = model.predict(input_data)

    return round(float(prediction[0]), 2)
