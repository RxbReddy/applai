from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.company import Company
from backend.repositories.base_repository import BaseRepository


class CompanyRepository(BaseRepository[Company]):
    def __init__(self, db: AsyncSession):
        super().__init__(Company, db)

    async def get_by_canonical_key(self, canonical_key: str) -> Company | None:
        result = await self.db.execute(select(Company).where(Company.canonical_key == canonical_key))
        return result.scalars().first()
