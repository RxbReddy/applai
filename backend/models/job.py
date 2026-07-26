from typing import Optional
from datetime import datetime
from sqlalchemy import String, Text, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.base import Base, UUIDMixin, TimestampMixin


class Job(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "jobs"

    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    company_id: Mapped[Optional[str]] = mapped_column(String(36), ForeignKey("companies.id"), nullable=True, index=True)
    
    provider_name: Mapped[str] = mapped_column(String(100), nullable=False)
    external_id: Mapped[str] = mapped_column(String(255), nullable=False)
    fingerprint: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    company_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    location: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    is_remote: Mapped[Optional[bool]] = mapped_column(nullable=True)
    job_type: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # Full-time, Contract, etc.
    salary_range: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    url: Mapped[str] = mapped_column(String(1024), nullable=False)
    
    description_text: Mapped[str] = mapped_column(Text, nullable=False)
    posted_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    
    # Extracted metadata
    required_skills: Mapped[Optional[list]] = mapped_column(JSON, nullable=True)
    preferred_skills: Mapped[Optional[list]] = mapped_column(JSON, nullable=True)
    tech_stack: Mapped[Optional[list]] = mapped_column(JSON, nullable=True)
    experience_years_required: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # Relationships
    user = relationship("User", back_populates="jobs")
    company = relationship("Company", back_populates="jobs")
    score = relationship("JobScore", back_populates="job", uselist=False, cascade="all, delete-orphan")
    ats_report = relationship("ATSReport", back_populates="job", uselist=False, cascade="all, delete-orphan")
    queue_item = relationship("ApplicationQueue", back_populates="job", uselist=False, cascade="all, delete-orphan")
    cover_letter = relationship("CoverLetter", back_populates="job", uselist=False, cascade="all, delete-orphan")
