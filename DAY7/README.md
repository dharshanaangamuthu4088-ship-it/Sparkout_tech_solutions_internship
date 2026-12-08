# Day 7 – SQLite Database Integration with FastAPI

## Project Overview
This project demonstrates how to integrate an SQLite database with FastAPI to build a Notes CRUD API and a Chat API with persistent message storage.

It covers database operations, parameterized SQL queries, dependency injection, validation, logging, error handling and automated testing using pytest.

## Features

### 1. Notes CRUD API
- Create a new note.
- Retrieve all notes.
- Retrieve a note using its ID.
- Update an existing note.
- Delete a note.

### 2. Chat API
- Accept user messages.
- Generate chatbot replies.
- Store user and assistant messages in SQLite.
- Retrieve chat history using a session ID.

### 3. Database Integration
- SQLite database using Python's `sqlite3` module.
- Automatic table creation.
- Primary keys and auto-increment IDs.
- Parameterized SQL queries to prevent SQL injection.
- Database connection management using FastAPI `Depends()`.

### 4. Validation and Error Handling
- Pydantic request validation.
- HTTP 404 errors for missing records.
- Friendly database error responses.
- Logging for API requests and database operations.

### 5. Automated Testing
- pytest framework.
- FastAPI TestClient.
- Separate temporary database for testing.
- Eight automated test cases covering CRUD, validation, chat storage and error handling.

## Technologies Used
- Python
- FastAPI
- SQLite
- SQL
- Pydantic
- pytest
- HTTPX
- Uvicorn

## Project Structure

```text
DAY7/
│
├── main.py
├── database.py
├── schemas.py
├── requirements.txt
├── notes.db
│
├── routers/
│   ├── __init__.py
│   ├── notes.py
│   └── chat.py
│
├── tests/
│   ├── __init__.py
│   └── test_notes.py
│
└── README.md
```

## Installation and Execution

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the FastAPI application

```bash
uvicorn main:app --reload
```

### 3. Open Swagger documentation

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/notes/` | Create a note |
| GET | `/notes/` | Retrieve all notes |
| GET | `/notes/{note_id}` | Retrieve a note |
| PUT | `/notes/{note_id}` | Update a note |
| DELETE | `/notes/{note_id}` | Delete a note |
| POST | `/chat/` | Send a chat message |
| GET | `/chat/history/{session_id}` | Retrieve chat history |

## Running Tests

Execute the following command from the project root:

```bash
pytest -v
```

### Test Results

- Total test cases: 8
- Passed: 8
- Failed: 0

All automated tests and manual API testing were completed successfully.

## Learning Outcomes

- Understanding relational databases and SQL operations.
- Integrating SQLite with Python applications.
- Building RESTful CRUD APIs using FastAPI.
- Using parameterized queries for secure database operations.
- Managing database connections with dependency injection.
- Implementing request validation and error handling.
- Writing automated API tests using pytest.

## Conclusion

Successfully developed and tested a database-backed FastAPI application with Notes CRUD operations and persistent chatbot message storage using SQLite.