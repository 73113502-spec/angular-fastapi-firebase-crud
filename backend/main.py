import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.firebase import firestore_db
from app.routers import users

app = FastAPI()

allowed_origins = [
    "http://localhost:4200",
    "http://127.0.0.1:4200",
]
frontend_url = os.environ.get("FRONTEND_URL")
if frontend_url:
    allowed_origins.append(frontend_url)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)

@app.get("/")
def home():
    return {"message": "Backend conectado con Firebase"}