from sqlalchemy import String, Integer, Float, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.database.base import Base, UUIDMixin, TimestampMixin


class UserSettings(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "user_settings"

    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False, unique=True)
    
    match_score_threshold: Mapped[float] = mapped_column(Float, default=72.0)
    search_keywords: Mapped[list] = mapped_column(JSON, default=list)
    preferred_locations: Mapped[list] = mapped_column(JSON, default=list)
    remote_only: Mapped[bool] = mapped_column(default=False)
    ai_provider: Mapped[str] = mapped_column(String(50), default="stub")
    job_providers: Mapped[list] = mapped_column(JSON, default=list)

    # Relationships
    user = relationship("User", back_populates="settings")
