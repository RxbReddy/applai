"""
SQLAlchemy ORM Model for Job Match Scores.

CREATE TABLE SQL:
CREATE TABLE job_scores (
    id VARCHAR(36) NOT NULL PRIMARY KEY,
    job_id VARCHAR(36) NOT NULL REFERENCES jobs(id) ON DELETE CASCADE,
    user_id VARCHAR(36) NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    total_score FLOAT NOT NULL,
    dimensions JSON NOT NULL,
    recommendation VARCHAR(50) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX ix_job_scores_job_id ON job_scores (job_id);
CREATE INDEX ix_job_scores_user_id ON job_scores (user_id);
CREATE INDEX ix_job_scores_total_score ON job_scores (total_score);
"""
from sqlalchemy import String, Float, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.base import Base, UUIDMixin, TimestampMixin


class JobScore(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "job_scores"

    job_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("jobs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )

    total_score: Mapped[float] = mapped_column(Float, nullable=False, index=True)
    dimensions: Mapped[list] = mapped_column(JSON, nullable=False)
    recommendation: Mapped[str] = mapped_column(String(50), nullable=False)

    # Relationships
    job = relationship("Job", back_populates="score")
    user = relationship("User", back_populates="scores")
