
from fastapi import FastAPI
from routers.students import router as students_router
from routers.chat import router as chat_router

app = FastAPI(
    title="Day 5 FastAPI Project",
    description="Student Management and Chatbot API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Hello World"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(students_router)
app.include_router(chat_router)
