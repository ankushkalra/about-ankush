from sqlalchemy.orm import Session
from about_ankush.app.repositories import note_repository
from about_ankush.app.repositories.note_repository import NoteRepository

class NoteService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.repo = NoteRepository(session)

    def get_notes(self, page: int, page_size: int):
        return self.repo.get_notes(page, page_size)

    def add_note(self, content: str):
        return self.repo.add_note(content)
