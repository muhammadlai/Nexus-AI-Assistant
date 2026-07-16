from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1 import chat

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

# CORS - Allow all origins (React frontend ke liye)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])

@app.get("/")
def root():
    return {
        "message": f"{settings.PROJECT_NAME} is running!",
        "version": settings.VERSION,
        "status": "online",
        "docs": "/docs"
    }
