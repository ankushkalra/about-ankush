from about_ankush.app.models.base.note import NoteBase
from datetime import datetime

class NoteResponse(NoteBase):
    id: int
    created_at: datetime
