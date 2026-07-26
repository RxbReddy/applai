from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.base import Base, UUIDMixin, TimestampMixin


class CoverLetter(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "cover_letters"

    job_id: Mapped[str] = mapped_column(String(36), ForeignKey("jobs.id"), nullable=False, unique=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    tone: Mapped[str] = mapped_column(String(50), default="professional")

    # Relationships
    job = relationship("Job", back_populates="cover_letter")
