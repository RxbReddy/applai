from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class JobBase(BaseModel):
    title: str
    company_name: str
    location: Optional[str] = None
    is_remote: Optional[bool] = False
    job_type: Optional[str] = "Full-time"
    salary_range: Optional[str] = None
    url: str
    description_text: str
    posted_at: Optional[datetime] = None


class JobCreate(JobBase):
    provider_name: str
    external_id: str
    fingerprint: str
    required_skills: Optional[list[str]] = []
    preferred_skills: Optional[list[str]] = []
    tech_stack: Optional[list[str]] = []
    experience_years_required: Optional[float] = None


class JobResponse(JobBase):
    id: str
    user_id: str
    company_id: Optional[str] = None
    provider_name: str
    external_id: str
    fingerprint: str
    required_skills: Optional[list[str]] = []
    preferred_skills: Optional[list[str]] = []
    tech_stack: Optional[list[str]] = []
    experience_years_required: Optional[float] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
