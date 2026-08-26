from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import projects

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(projects.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to CloudDeploy Hub API 🚀"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }