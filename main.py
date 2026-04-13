from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "task-api running",
        "env": os.getenv("APP_ENV", "dev")
    }

@app.get("/tasks")
def tasks():
    return [{"id": 1, "title": "Learn CI/CD"}]