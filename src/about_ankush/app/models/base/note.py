from pydantic import BaseModel
from datetime import datetime

class NoteBase(BaseModel):
    title: str | None = None
    content:str 
