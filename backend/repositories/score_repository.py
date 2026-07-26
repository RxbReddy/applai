from typing import Sequence, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.scoring import JobScore
from backend.repositories.base_repository import BaseRepository


class ScoreRepository(BaseRepository[JobScore]):
    def __init__(self, db: AsyncSession):
        super().__init__(JobScore, db)

    async def get_by_job_and_user(self, job_id: str, user_id: str) -> Optional[JobScore]:
        stmt = select(JobScore).where(JobScore.job_id == job_id, JobScore.user_id == user_id)
        result = await self.db.execute(stmt)
        return result.scalars().first()

    async def get_user_scores(self, user_id: str, skip: int = 0, limit: int = 50) -> Sequence[JobScore]:
        stmt = (
            select(JobScore)
            .where(JobScore.user_id == user_id)
            .order_by(JobScore.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        result = await self.db.execute(stmt)
        return result.scalars().all()
