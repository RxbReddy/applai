from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ResumeBase(BaseModel):
    title: str
    is_master: bool = False
    raw_text: str


class ResumeCreate(ResumeBase):
    file_path: Optional[str] = None
    parsed_profile: Optional[dict] = None
    target_job_id: Optional[str] = None


class ResumeResponse(ResumeBase):
    id: str
    user_id: str
    file_path: Optional[str] = None
    parsed_profile: Optional[dict] = None
    target_job_id: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
