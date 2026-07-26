from enum import Enum
from sqlalchemy import String, Enum as SQLEnum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.base import Base, UUIDMixin, TimestampMixin


class ApplicationStatus(str, Enum):
    DISCOVERED = "Discovered"
    SCORED = "Scored"
    RESEARCH_COMPLETE = "Research Complete"
    RESUME_READY = "Resume Ready"
    COVER_LETTER_READY = "Cover Letter Ready"
    READY_TO_APPLY = "Ready To Apply"
    APPLIED = "Applied"
    INTERVIEW = "Interview"
    OFFER = "Offer"
    REJECTED = "Rejected"
    ARCHIVED = "Archived"


class ApplicationQueue(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "application_queue"

    job_id: Mapped[str] = mapped_column(String(36), ForeignKey("jobs.id"), nullable=False, unique=True)
    status: Mapped[ApplicationStatus] = mapped_column(
        SQLEnum(ApplicationStatus),
        default=ApplicationStatus.DISCOVERED,
        nullable=False,
        index=True
    )
    notes: Mapped[str] = mapped_column(String(1024), default="")

    # Relationships
    job = relationship("Job", back_populates="queue_item")
