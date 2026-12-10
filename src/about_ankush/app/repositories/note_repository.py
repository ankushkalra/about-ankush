from sqlalchemy import select
from sqlalchemy.orm import Session

from about_ankush.app.shared.database import engine
from about_ankush.app.models.base.models import Note

class NoteRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_notes(self, page: int, page_size: int):
        offset = (page - 1) * page_size
        stmt = (
            select(Note)
            .order_by(Note.created_at.desc())
            .offset(offset)
            .limit(page_size)
        )
        notes = self.session.scalars(stmt).all()

        return [
            {"id": note.id, "content": note.content, "created_at": note.created_at}
            for note in notes
        ]

    def add_note(self, content: str):
            note = Note(content=content)

            self.session.add(note)
            self.session.commit()
            self.session.refresh(note)

            return {"id": note.id, "content": note.content, "created_at": note.created_at }

