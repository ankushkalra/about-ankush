from pydantic import BaseModel
from datetime import datetime

class NoteBase(BaseModel):
    content:str 
