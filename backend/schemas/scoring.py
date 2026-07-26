from datetime import datetime
from typing import Literal, List
from pydantic import BaseModel, ConfigDict


class DimensionScore(BaseModel):
    dimension: Literal[
        "skills_overlap",
        "experience_level_fit",
        "company_culture_fit",
        "salary_alignment",
        "location_flexibility",
    ]
    score: float  # 0.0 to 100.0
    weight: float
    reasoning: str

    model_config = ConfigDict(from_attributes=True)


class MatchScore(BaseModel):
    job_id: str
    user_id: str
    total_score: float  # weighted average
    dimensions: List[DimensionScore]
    recommendation: Literal["strong_apply", "apply", "consider", "skip"]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
