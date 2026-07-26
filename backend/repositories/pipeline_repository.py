from typing import Sequence
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.pipeline_run import PipelineRun
from backend.repositories.base_repository import BaseRepository


class PipelineRepository(BaseRepository[PipelineRun]):
    def __init__(self, db: AsyncSession):
        super().__init__(PipelineRun, db)

    async def get_latest_user_run(self, user_id: str) -> PipelineRun | None:
        result = await self.db.execute(
            select(PipelineRun).where(PipelineRun.user_id == user_id).order_by(PipelineRun.created_at.desc())
        )
        return result.scalars().first()
