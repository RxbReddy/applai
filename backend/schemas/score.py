from datetime import datetime
from pydantic import BaseModel


class ScoreResponse(BaseModel):
    id: str
    job_id: str
    overall_score: float
    confidence: float
    skills_score: float
    experience_score: float
    industry_score: float
    tech_stack_score: float
    culture_score: float
    score_breakdown: dict
    reasoning: str
    created_at: datetime

from backend.schemas.scoring import DimensionScore, MatchScore

__all__ = ["ScoreResponse", "DimensionScore", "MatchScore"]

