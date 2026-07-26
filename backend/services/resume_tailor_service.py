from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from backend.schemas.ats import ATSReport


class ResumeTailorService:
    """Stub service for M5 resume tailoring and keyword optimization."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def audit_resume(self, user_id: str, job_id: str) -> ATSReport:
        """Audits user resume against job description."""
        raise NotImplementedError("M5 Resume Tailor Service stub — to be implemented in Milestone 5")

    async def generate_tailored_resume(self, user_id: str, job_id: str) -> str:
        """Generates tailored resume text for a target job."""
        raise NotImplementedError("M5 Resume Tailor Service stub — to be implemented in Milestone 5")
