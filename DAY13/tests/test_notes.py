
import sqlite3

import pytest
from fastapi.testclient import TestClient

from main import app
from database import get_db, init_db


@pytest.fixture
def client(tmp_path):

    # Create a separate test database
    test_db = tmp_path / "test_notes.db"

    init_db(test_db)

    # Provide a test database connection for each request
    def override_get_db():

        connection = sqlite3.connect(test_db)
        connection.row_factory = sqlite3.Row

        try:
            yield connection
        finally:
            connection.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    # Remove dependency override after testing
    app.dependency_overrides.clear()


# Test 1: Create a note
def test_create_note(client):

    response = client.post(
        "/notes/",
        json={
            "title": "Python Learning",
            "content": "Learn FastAPI and SQLite"
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Python Learning"


# Test 2: Get all notes
def test_get_notes(client):

    client.post(
        "/notes/",
        json={
            "title": "Machine Learning",
            "content": "Learn ML concepts"
        }
    )

    response = client.get("/notes/")

    assert response.status_code == 200
    assert len(response.json()) == 1


# Test 3: Get note by ID
def test_get_note_by_id(client):

    create_response = client.post(
        "/notes/",
        json={
            "title": "Database",
            "content": "Learn SQL"
        }
    )

    note_id = create_response.json()["id"]

    response = client.get(f"/notes/{note_id}")

    assert response.status_code == 200
    assert response.json()["title"] == "Database"


# Test 4: Update a note
def test_update_note(client):

    create_response = client.post(
        "/notes/",
        json={
            "title": "Old Title",
            "content": "Old Content"
        }
    )

    note_id = create_response.json()["id"]

    response = client.put(
        f"/notes/{note_id}",
        json={
            "title": "Updated Title",
            "content": "Updated Content"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"


# Test 5: Delete a note
def test_delete_note(client):

    create_response = client.post(
        "/notes/",
        json={
            "title": "Delete Me",
            "content": "Temporary note"
        }
    )

    note_id = create_response.json()["id"]

    response = client.delete(f"/notes/{note_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Note deleted successfully"


# Test 6: Check 404 error
def test_note_not_found(client):

    response = client.get("/notes/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Note not found"


# Test 7: Check validation error
def test_invalid_note(client):

    response = client.post(
        "/notes/",
        json={
            "title": "",
            "content": "Test content"
        }
    )

    assert response.status_code == 422


# Test 8: Store chat messages
def test_chat_storage(client):

    response = client.post(
        "/chat/",
        json={
            "session_id": "test101",
            "message": "hello"
        }
    )

    assert response.status_code == 200
    assert response.json()["reply"].startswith("Hello")

    history = client.get("/chat/history/test101")

    assert history.status_code == 200
    assert len(history.json()) == 2
