"""
Company Intelligence Service.

Responsibilities:
  - Serve as the single entry point for all company intelligence operations.
  - Maintain a cache keyed by canonical domain or normalized name.
  - Re-research companies whose profiles are stale (> CACHE_TTL_DAYS old).
  - Attach company records to Job rows via company_id.
"""
from datetime import datetime, timezone, timedelta
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.company import Company
from backend.repositories.company_repository import CompanyRepository
from backend.agents.research_agent import CompanyResearchAgent
from backend.providers.factory import ProviderFactory
from backend.utils.normalizer import canonical_company_key
from backend.utils.logger import logger

# Companies whose last_researched_at is older than this will be re-researched
CACHE_TTL_DAYS = 7


class CompanyService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.company_repo = CompanyRepository(db)

    def _is_stale(self, company: Company) -> bool:
        """Returns True if intelligence profile is missing or older than CACHE_TTL_DAYS."""
        if not company.last_researched_at or not company.mission:
            return True
        cutoff = datetime.now(timezone.utc) - timedelta(days=CACHE_TTL_DAYS)
        return company.last_researched_at < cutoff

    async def get_or_research_company(
        self,
        company_name: str,
        domain: Optional[str] = None,
        website_url: Optional[str] = None,
    ) -> Company:
        """
        Fetches the company from cache or triggers a fresh research pipeline.
        Domain-keyed lookup always wins over name-keyed lookup (more reliable).
        """
        key = canonical_company_key(company_name, domain)
        existing = await self.company_repo.get_by_canonical_key(key)

        if existing and not self._is_stale(existing):
            logger.info(f"Cache HIT for company '{company_name}' (key={key})")
            return existing

        logger.info(f"Cache MISS or stale for '{company_name}' — triggering research agent")

        # Initialize the research agent with the configured AI provider
        ai_provider = ProviderFactory.get_ai_provider()
        agent = CompanyResearchAgent(ai_provider=ai_provider)
        intel = await agent.execute(
            company_name=company_name,
            website_url=website_url,
            domain=domain,
        )

        now = datetime.now(timezone.utc)

        if existing:
            # Update in-place
            existing.mission = intel.get("mission")
            existing.vision = intel.get("vision")
            existing.industry = intel.get("industry")
            existing.products_services = intel.get("products_services")
            existing.engineering_culture = intel.get("engineering_culture")
            existing.tech_stack = intel.get("tech_stack")
            existing.ai_adoption = intel.get("ai_adoption")
            existing.hiring_trends = intel.get("hiring_trends")
            existing.raw_intelligence = intel
            existing.last_researched_at = now
            return await self.company_repo.update(existing)

        # Create new company record
        new_company = Company(
            name=company_name,
            canonical_key=key,
            domain=domain,
            website_url=website_url,
            industry=intel.get("industry"),
            mission=intel.get("mission"),
            vision=intel.get("vision"),
            products_services=intel.get("products_services"),
            engineering_culture=intel.get("engineering_culture"),
            tech_stack=intel.get("tech_stack"),
            ai_adoption=intel.get("ai_adoption"),
            hiring_trends=intel.get("hiring_trends"),
            raw_intelligence=intel,
            last_researched_at=now,
        )
        return await self.company_repo.create(new_company)

    async def get_all_companies(self, skip: int = 0, limit: int = 50) -> list[Company]:
        """Returns all researched companies, most recently updated first."""
        return list(await self.company_repo.get_all(skip=skip, limit=limit))

    async def get_company_by_id(self, company_id: str) -> Optional[Company]:
        return await self.company_repo.get_by_id(company_id)
