
from fastapi.testclient import TestClient
from unittest.mock import patch

from main import app
from db import init_db

# Initialize database before running tests
init_db()

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_prediction_endpoint():
    response = client.post(
        "/predict/",
        json={"study_hours": 7}
    )

    assert response.status_code == 200
    assert response.json()["study_hours"] == 7
    assert "predicted_score" in response.json()


@patch(
    "routers.chat.ask_question",
    return_value={
        "answer": "Students need 75% attendance.",
        "sources": ["attendance_rules.txt"]
    }
)
def test_chat_endpoint(mock_ask):
    response = client.post(
        "/chat/",
        json={"message": "What is the attendance requirement?"}
    )

    assert response.status_code == 200
    assert response.json()["answer"] == "Students need 75% attendance."
    assert response.json()["sources"] == ["attendance_rules.txt"]

    mock_ask.assert_called_once()


def test_history_endpoint():
    response = client.get("/history/")

    assert response.status_code == 200
    assert "total_conversations" in response.json()
    assert "history" in response.json()


def test_invalid_prediction():
    response = client.post(
        "/predict/",
        json={"study_hours": 30}
    )

    assert response.status_code == 422
