
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from routers import predict, chat, history
from db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="Student Help AI Assistant",
    description="RAG-based college chatbot and student performance prediction",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Student Help AI Assistant is running!"
    }


app.include_router(predict.router)
app.include_router(chat.router)
app.include_router(history.router)

app.mount(
    "/",
    StaticFiles(directory=BASE_DIR / "static", html=True),
    name="static"
)
