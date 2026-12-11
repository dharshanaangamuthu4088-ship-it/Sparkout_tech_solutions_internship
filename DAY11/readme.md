# DAY 11 – Unsupervised Learning, Pipelines & ML Deployment

## Objective
To understand unsupervised learning, feature scaling, ML pipelines, model serialization and deployment using FastAPI.

## Concepts Covered
1. K-Means Clustering
2. Elbow Method
3. StandardScaler
4. Scikit-learn Pipeline
5. Joblib
6. FastAPI
7. Pydantic Validation
8. Model Loading at Startup
9. REST API Prediction
10. Model Versioning

## Implementation

### K-Means Clustering
- Loaded the Iris dataset.
- Standardized numerical features.
- Applied K-Means clustering.
- Used the Elbow Method to examine the suitable number of clusters.

### FastAPI Deployment
- Loaded the trained classification model from Day 10.
- Implemented Pydantic input validation.
- Loaded the model during application startup.
- Created GET `/`, GET `/health` and POST `/predict`.
- Returned predicted flower species, confidence and model version.
- Tested API endpoints using Swagger UI.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- FastAPI
- Uvicorn
- Pydantic

## Files
- `main.py` – FastAPI application.
- `schemas.py` – Input validation.
- `model.joblib` – Trained classification model.
- `clustering.py` – K-Means implementation.
- `check_model.py` – Model loading verification.
- `requirements.txt` – Required libraries.

## Outcome
Successfully implemented K-Means clustering and deployed the trained Iris classification model through FastAPI with validated inputs and prediction confidence.
