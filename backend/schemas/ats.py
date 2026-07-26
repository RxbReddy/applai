from datetime import datetime
from typing import List, Dict, Optional
from pydantic import BaseModel, ConfigDict


class ATSReport(BaseModel):
    id: Optional[str] = None
    job_id: str
    user_id: str
    overall_ats_score: float
    missing_keywords: List[str]
    suggested_replacements: Dict[str, str]
    section_scores: Dict[str, float]
    readability_score: float
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
