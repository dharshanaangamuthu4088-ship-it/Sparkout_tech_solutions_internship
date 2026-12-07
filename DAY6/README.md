# Day 6 – Advanced FastAPI

## Project Overview

This project demonstrates advanced FastAPI concepts, including Pydantic validation, API routing, dependency injection, asynchronous endpoints, environment configuration, CORS middleware, and in-memory session management.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Pydantic Settings
- Uvicorn
- Python-dotenv

## Project Structure

```text
DAY6/
│
├── main.py
├── schemas.py
├── dependencies.py
├── config.py
├── requirements.txt
├── .env
│
└── routers/
    ├── __init__.py
    ├── chat.py
    └── students.py
```

## Features Implemented

### 1. Pydantic Models
- Created ChatRequest and ChatResponse models.
- Created StudentIn and StudentOut models.
