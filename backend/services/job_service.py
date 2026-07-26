from typing import Sequence, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.job import Job
from backend.models.application_queue import ApplicationQueue, ApplicationStatus
from backend.repositories.job_repository import JobRepository
from backend.repositories.queue_repository import QueueRepository
from backend.schemas.job import JobCreate
from backend.utils.logger import logger


class JobService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.job_repo = JobRepository(db)
        self.queue_repo = QueueRepository(db)

    async def add_or_deduplicate_job(self, user_id: str, job_data: JobCreate) -> Job | None:
        """Stores a job if new, skipping duplicate fingerprints."""
        existing = await self.job_repo.get_by_fingerprint(job_data.fingerprint)
        if existing:
            logger.info(f"Deduplicated job fingerprint: {job_data.fingerprint} ({job_data.title} at {job_data.company_name})")
            return None

        new_job = Job(
            user_id=user_id,
            provider_name=job_data.provider_name,
            external_id=job_data.external_id,
            fingerprint=job_data.fingerprint,
            title=job_data.title,
            company_name=job_data.company_name,
            location=job_data.location,
            is_remote=job_data.is_remote,
            job_type=job_data.job_type,
            salary_range=job_data.salary_range,
            url=job_data.url,
            description_text=job_data.description_text,
            posted_at=job_data.posted_at,
            required_skills=job_data.required_skills,
            preferred_skills=job_data.preferred_skills,
            tech_stack=job_data.tech_stack,
            experience_years_required=job_data.experience_years_required,
        )
        saved_job = await self.job_repo.create(new_job)

        # Automatically add item into Application Queue in DISCOVERED state
        queue_item = ApplicationQueue(
            job_id=saved_job.id,
            status=ApplicationStatus.DISCOVERED,
        )
        await self.queue_repo.create(queue_item)

        return saved_job

    async def get_user_jobs(
        self,
        user_id: str,
        query: Optional[str] = None,
        company_name: Optional[str] = None,
        remote_only: Optional[bool] = False,
        skip: int = 0,
        limit: int = 50,
    ) -> Sequence[Job]:
        return await self.job_repo.get_user_jobs_filtered(
            user_id=user_id,
            query=query,
            company_name=company_name,
            remote_only=remote_only,
            skip=skip,
            limit=limit,
        )
