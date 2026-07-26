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

    class Config:
        from_attributes = True
