from datetime import datetime
from pydantic import BaseModel


class ATSReportResponse(BaseModel):
    id: str
    job_id: str
    ats_score: float
    matched_keywords: list[str]
    missing_keywords: list[str]
    suggested_improvements: list[str]
    confidence: float
    created_at: datetime

    class Config:
        from_attributes = True
