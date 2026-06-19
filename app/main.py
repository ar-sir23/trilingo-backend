from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.db import engine
from app.models.models import Base
from app.routers import auth, words, chapters
import os

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TriLingo API", version="2.0.0")

origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    os.getenv("FRONTEND_URL", ""),
    "https://*.vercel.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(words.router)
app.include_router(chapters.router)

@app.get("/")
def root():
    return {"app": "TriLingo", "version": "2.0.0", "status": "running"}
