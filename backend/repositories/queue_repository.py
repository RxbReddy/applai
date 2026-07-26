from typing import Sequence
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.application_queue import ApplicationQueue, ApplicationStatus
from backend.repositories.base_repository import BaseRepository


class QueueRepository(BaseRepository[ApplicationQueue]):
    def __init__(self, db: AsyncSession):
        super().__init__(ApplicationQueue, db)

    async def get_by_job_id(self, job_id: str) -> ApplicationQueue | None:
        result = await self.db.execute(select(ApplicationQueue).where(ApplicationQueue.job_id == job_id))
        return result.scalars().first()

    async def get_by_status(self, status: ApplicationStatus) -> Sequence[ApplicationQueue]:
        result = await self.db.execute(
            select(ApplicationQueue).where(ApplicationQueue.status == status).order_by(ApplicationQueue.updated_at.desc())
        )
        return result.scalars().all()
