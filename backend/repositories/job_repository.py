from typing import Sequence, Optional
from sqlalchemy import select, or_, and_
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.job import Job
from backend.repositories.base_repository import BaseRepository


class JobRepository(BaseRepository[Job]):
    def __init__(self, db: AsyncSession):
        super().__init__(Job, db)

    async def get_by_fingerprint(self, fingerprint: str) -> Job | None:
        result = await self.db.execute(select(Job).where(Job.fingerprint == fingerprint))
        return result.scalars().first()

    async def get_user_jobs_filtered(
        self,
        user_id: str,
        query: Optional[str] = None,
        company_name: Optional[str] = None,
        remote_only: Optional[bool] = False,
        skip: int = 0,
        limit: int = 50,
    ) -> Sequence[Job]:
        stmt = select(Job).where(Job.user_id == user_id)

        if query:
            search_pattern = f"%{query}%"
            stmt = stmt.where(
                or_(
                    Job.title.ilike(search_pattern),
                    Job.company_name.ilike(search_pattern),
                    Job.description_text.ilike(search_pattern),
                )
            )

        if company_name:
            stmt = stmt.where(Job.company_name.ilike(f"%{company_name}%"))

        if remote_only:
            stmt = stmt.where(Job.is_remote == True)

        stmt = stmt.order_by(Job.created_at.desc()).offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return result.scalars().all()
