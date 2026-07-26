from typing import Optional
from sqlalchemy import String, Text, JSON, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.base import Base, UUIDMixin, TimestampMixin


class ResumeVersion(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "resume_versions"

    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    is_master: Mapped[bool] = mapped_column(Boolean, default=False)
    
    file_path: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    raw_text: Mapped[str] = mapped_column(Text, nullable=False)
    
    # Structured Parsed Resume
    parsed_profile: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    # Structure:
    # {
    #   "skills": [...],
    #   "experience": [{"title": "", "company": "", "duration": "", "bullets": []}],
    #   "education": [...],
    #   "projects": [...]
    # }
    
    target_job_id: Mapped[Optional[str]] = mapped_column(String(36), nullable=True)

    # Relationships
    user = relationship("User", back_populates="resumes")
