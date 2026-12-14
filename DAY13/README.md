
# Day 13 - Generative AI & LLM APIs: GREETZY AI

## Project Overview

GREETZY AI is a Generative AI chatbot built using FastAPI, Google Gemini API and SQLite.

It supports normal AI responses, streaming responses and conversation history.

## Technologies Used

- Python
- FastAPI
- Google Gemini API
- Google Gen AI SDK
- SQLite
- HTML
- CSS
- JavaScript
- Pydantic

## Features

1. Gemini-powered chatbot.
2. System prompt and conversation history.
3. User and assistant message roles.
4. Last 10 messages sent to Gemini.
5. Streaming AI responses.
6. Rule-based fallback when the API key is unavailable.
7. SQLite conversation storage.
8. Error handling for failed AI requests.
9. Simple web-based chatbot interface.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Chatbot interface |
| GET | /health | Health check |
| POST | /chat/ | Normal AI response |
| POST | /chat/stream | Streaming AI response |
| GET | /chat/history/{session_id} | Retrieve conversation history |

## Installation

Install dependencies:

    pip install -r requirements.txt

Create a .env file:

    GEMINI_API_KEY=your_api_key

Start the server:

    uvicorn main:app --reload

## Access

Chatbot interface:

    http://127.0.0.1:8000/

Swagger documentation:

    http://127.0.0.1:8000/docs

## Database

SQLite stores user and assistant messages with session IDs and timestamps.

The chatbot retrieves the latest 10 messages from the same session to provide conversation context.

## Responsible AI

- Uses system instructions to encourage accurate responses.
- Avoids intentionally inventing facts.
- Keeps API keys outside source control.
- Provides fallback responses when the API key is unavailable.
