# Day 5 – FastAPI: Student Management & Chatbot API

## Project Overview

This project demonstrates the development of REST APIs using **FastAPI** and **Uvicorn**.

It includes a Hello World API, health check endpoint, student management APIs integrated with a CSV dataset, and a rule-based chatbot API.

The project also demonstrates HTTP methods, path parameters, query parameters, JSON request and response handling, Pydantic schemas, and API documentation using Swagger UI and ReDoc.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- CSV
- REST API
- JSON

## Project Structure

```text
DAY5/
│
├── main.py
├── schemas.py
├── requirements.txt
│
├── routers/
│   ├── __init__.py
│   ├── students.py
│   └── chat.py
│
├── services/
│   ├── __init__.py
│   └── chatbot_service.py
│
└── data/
    └── clean.csv
```

## Features Implemented

### 1. Hello World API
- Endpoint: `/`
- Method: GET
- Returns a welcome message in JSON format.

### 2. Health Check API
- Endpoint: `/health`
- Method: GET
- Checks whether the application is running.
- Returns the application status.

### 3. Student Details API
- Endpoint: `/students/{student_id}`
- Method: GET
- Uses path parameters to retrieve student details based on their ID.
- Returns a 404 response if the student is not found.

### 4. Student Department Filter API
- Endpoint: `/students?dept=CSE`
- Method: GET
- Uses query parameters to filter students by department.
- Reads student records from the Day 4 `clean.csv` dataset.

**Note:** Student IDs and department labels are generated for API practice because the original dataset does not contain these fields.

### 5. Chatbot API
- Endpoint: `/chat`
- Method: POST
- Accepts a user message in JSON format.
- Returns a rule-based chatbot response.

Example request:

```json
{
    "message": "hello"
}
```

Example response:

```json
{
    "reply": "Hello! How can I help you?"
}
```

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Navigate to the DAY5 directory and execute:

```bash
uvicorn main:app --reload
```

The application runs at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

All API endpoints can be tested through Swagger UI.

## HTTP Methods Covered

| Method | Purpose |
|---|---|
| GET | Retrieve data |
| POST | Send data to the server |
| PUT | Update existing data |
| DELETE | Delete data |

## HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 400 | Bad request |
| 404 | Resource not found |
| 500 | Internal server error |

## Learning Outcomes

- Understood REST API fundamentals.
- Learned the differences between FastAPI and Flask.
- Created GET and POST endpoints.
- Implemented path and query parameters.
- Handled JSON request bodies and responses.
- Used Pydantic models for data validation.
- Organized APIs using routers and schemas.
- Integrated CSV data with FastAPI.
- Connected a rule-based chatbot to an API.
- Tested APIs using Swagger UI and ReDoc.

## Conclusion

Successfully developed a Student Management and Chatbot REST API using FastAPI. This project provided practical experience in API development, request handling, data validation, CSV integration, and API testing.