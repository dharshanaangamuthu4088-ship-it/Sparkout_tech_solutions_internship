
import logging
import sqlite3

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from database import init_db
from routers import notes, chat


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Initialize database
init_db()


# Static folder
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"


# Create FastAPI application
app = FastAPI(
    title="GREETZY AI - Generative AI Chatbot",
    description="Gemini-powered chatbot with SQLite history and streaming",
    version="2.0.0"
)


# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Serve static files
app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)


# Register routers
app.include_router(notes.router)
app.include_router(chat.router)


@app.get("/")
def home():

    return FileResponse(
        STATIC_DIR / "index.html"
    )


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


# Database error handler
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


# Request logging middleware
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
