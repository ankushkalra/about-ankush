from os import wait
from typing import Annotated
from about_ankush.app.routes.base_routes import BaseRoutes
from fastapi import APIRouter, Depends, Path, Query, status
from about_ankush.app.models.request.note_create import NoteCreateRequest
from about_ankush.app.models.response.note import NoteResponse
from sqlalchemy.orm import Session
from about_ankush.app.shared.database import engine, get_session
from about_ankush.app.services.note_service import NoteService
from fastapi import APIRouter

def get_note_service(session: Session = Depends(get_session)) -> NoteService:
    return NoteService(session)

class NoteRoutes(BaseRoutes):
    """Routes for Notes"""

    def get_router(self) -> APIRouter:
        router = super().get_router()


        @router.get("/notes", response_model=list[NoteResponse])
        def read_notes(page: Annotated[int, Query(ge=1, description="Page number to retrieve")], page_size: int, service: NoteService = Depends(get_note_service)):
            return service.get_notes(page, page_size)


        @router.post("/notes", response_model=NoteResponse)
        def create_note(
            note: NoteCreateRequest,
            service: NoteService= Depends(get_note_service)
        ):
            return service.add_note(note.content)

        return router
