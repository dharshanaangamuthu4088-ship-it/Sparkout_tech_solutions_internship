
import logging
import sqlite3

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from database import init_db
from routers import notes, chat


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Initialize database tables
init_db()


# Create FastAPI application
app = FastAPI(
    title="Day 7 - Notes and Chat API",
    description="SQLite CRUD API with Chat Storage and Testing",
    version="1.0.0"
)


# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Register routers
app.include_router(notes.router)
app.include_router(chat.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Day 7 Notes and Chat API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Friendly database error response
@app.exception_handler(sqlite3.Error)
async def database_error_handler(
    request: Request,
    exc: sqlite3.Error
):
    logger.exception("Database error occurred")

    return JSONResponse(
        status_code=500,
        content={
            "detail": "A database error occurred. Please try again later."
        }
    )


# Log API requests
@app.middleware("http")
async def log_requests(request: Request, call_next):

    logger.info(
        "Request started: %s %s",
        request.method,
        request.url.path
    )

    response = await call_next(request)

    logger.info(
        "Request completed with status: %s",
        response.status_code
    )

    return response
