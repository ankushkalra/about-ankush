from fastapi import FastAPI, Body, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session
from about_ankush.app.shared.database import engine
from about_ankush.app.routes.note_routes import NoteRoutes
from about_ankush.app.routes.resume_routes import ResumeRoutes

app = FastAPI()

origins = [
    "http://localhost:1234",
    "http://127.0.0.1:1234",
    "https://ankushkalra.com",
    "https://www.ankushkalra.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        value = result.scalar()

    return { "database_value" : value }

app.include_router(NoteRoutes().get_router())
app.include_router(ResumeRoutes().get_router())
