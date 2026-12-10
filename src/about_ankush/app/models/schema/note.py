from sqlalchemy import Integer, Text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

from datetime import datetime

from .base import Base

class Note(Base):
    __tablename__ = "notes"
    # __table_args__ = (Index("ix_use_case_name", "name"),)

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True,autoincrement=True
    )
    title: Mapped[str | None] = mapped_column(Text)
    content: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
