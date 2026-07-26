from enum import Enum
from typing import Optional
from sqlalchemy import String, Integer, Float, Enum as SQLEnum, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.base import Base, UUIDMixin, TimestampMixin


class PipelineStatus(str, Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class PipelineRun(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "pipeline_runs"

    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    status: Mapped[PipelineStatus] = mapped_column(
        SQLEnum(PipelineStatus),
        default=PipelineStatus.PENDING,
        nullable=False
    )
    
    current_stage: Mapped[str] = mapped_column(String(100), default="Idle")
    search_window_hours: Mapped[int] = mapped_column(Integer, default=6)
    
    jobs_found: Mapped[int] = mapped_column(Integer, default=0)
    jobs_ranked: Mapped[int] = mapped_column(Integer, default=0)
    companies_researched: Mapped[int] = mapped_column(Integer, default=0)
    materials_prepared: Mapped[int] = mapped_column(Integer, default=0)
    
    tokens_used: Mapped[int] = mapped_column(Integer, default=0)
    error_message: Mapped[Optional[str]] = mapped_column(String(2048), nullable=True)
    execution_logs: Mapped[Optional[list]] = mapped_column(JSON, nullable=True)

    # Relationships
    user = relationship("User", back_populates="pipeline_runs")
