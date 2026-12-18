from os import wait
from typing import Annotated

from fastapi.responses import FileResponse
from about_ankush.app.routes.base_routes import BaseRoutes
from fastapi import APIRouter, Depends, HTTPException, Query, status
from about_ankush.app.models.request.note_create import NoteCreateRequest
from about_ankush.app.models.response.note import NoteResponse
from sqlalchemy.orm import Session
from about_ankush.app.shared.database import engine, get_session
from fastapi import APIRouter
from pathlib import Path

PDF_DIR = Path("src/about_ankush/app/files").resolve()

class ResumeRoutes(BaseRoutes):
    """Routes for Resume"""

    def get_router(self) -> APIRouter:
        router = super().get_router()


        @router.get("/resume")
        def read_resume():
            print("PDF_DIR = ", PDF_DIR)
            file_path = (PDF_DIR / "resume.pdf").resolve()
            print("file_path = ", file_path)

            if not file_path.is_relative_to(PDF_DIR) or not file_path.is_file():
                raise HTTPException(status_code=404, detail="Resume not found")

            return FileResponse(
                path=file_path,
                media_type="application/pdf",
                filename=file_path.name,
                content_disposition_type="inline",
            )


        return router
