from sqlalchemy import String, Float, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.base import Base, UUIDMixin, TimestampMixin


class ATSReport(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "ats_reports"

    job_id: Mapped[str] = mapped_column(String(36), ForeignKey("jobs.id"), nullable=False, unique=True)
    
    ats_score: Mapped[float] = mapped_column(Float, nullable=False)
    matched_keywords: Mapped[list] = mapped_column(JSON, nullable=False)
    missing_keywords: Mapped[list] = mapped_column(JSON, nullable=False)
    suggested_improvements: Mapped[list] = mapped_column(JSON, nullable=False)
    confidence: Mapped[float] = mapped_column(Float, default=1.0)

    # Relationships
    job = relationship("Job", back_populates="ats_report")
