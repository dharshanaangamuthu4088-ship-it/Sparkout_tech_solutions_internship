import joblib
from pathlib import Path

# Get the model file path
model_path = Path("model.joblib")

# Load the saved model
model = joblib.load(model_path)

print("Model loaded successfully!")
print(model)