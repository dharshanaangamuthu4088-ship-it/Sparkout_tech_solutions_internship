
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import chat, students
from config import settings

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Day 6 Advanced FastAPI"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(chat.router)
app.include_router(students.router)
