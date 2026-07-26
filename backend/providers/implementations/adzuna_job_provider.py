from datetime import datetime, timezone, timedelta
from typing import Optional
import httpx
from backend.config.settings import settings
from backend.providers.base.job_provider import AbstractJobProvider
from backend.schemas.job import JobCreate
from backend.utils.dedup import generate_job_fingerprint
from backend.utils.logger import logger


class AdzunaJobProvider(AbstractJobProvider):
    """Job aggregator provider supporting Adzuna API with fallbacks to public RemoteOK jobs API."""

    def __init__(self, app_id: Optional[str] = None, app_key: Optional[str] = None):
        self.app_id = app_id or settings.ADZUNA_APP_ID
        self.app_key = app_key or settings.ADZUNA_APP_KEY

    @property
    def provider_name(self) -> str:
        return "adzuna"

    async def fetch_jobs(
        self,
        keywords: list[str],
        locations: list[str],
        hours_back: int = 6,
        limit: int = 100,
    ) -> list[JobCreate]:
        # If API credentials are present, query Adzuna REST API
        if self.app_id and self.app_key:
            return await self._fetch_from_adzuna(keywords, locations, hours_back, limit)
        else:
            logger.info("Adzuna credentials not configured. Falling back to public job discovery feeds.")
            return await self._fetch_from_public_feed(keywords, hours_back, limit)

    async def _fetch_from_adzuna(
        self,
        keywords: list[str],
        locations: list[str],
        hours_back: int,
        limit: int,
    ) -> list[JobCreate]:
        query_what = " ".join(keywords)
        max_days = max(1, int(hours_back / 24) + 1)
        url = f"https://api.adzuna.com/v1/api/jobs/us/search/1"

        params = {
            "app_id": self.app_id,
            "app_key": self.app_key,
            "results_per_page": min(limit, 50),
            "what": query_what,
            "max_days_old": max_days,
        }

        results: list[JobCreate] = []
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(url, params=params)
                if response.status_code == 200:
                    data = response.json()
                    for item in data.get("results", []):
                        company_name = item.get("company", {}).get("display_name", "Unknown Company")
                        title = item.get("title", "Software Engineer")
                        loc_display = item.get("location", {}).get("display_name", "Remote")
                        job_url = item.get("redirect_url", "")
                        desc = item.get("description", "")
                        salary_min = item.get("salary_min")
                        salary_max = item.get("salary_max")
                        salary_str = f"${int(salary_min):,} - ${int(salary_max):,}" if salary_min and salary_max else None
                        
                        fp = generate_job_fingerprint(company_name, title, loc_display)
                        
                        job = JobCreate(
                            provider_name="adzuna",
                            external_id=str(item.get("id", fp)),
                            fingerprint=fp,
                            title=title,
                            company_name=company_name,
                            location=loc_display,
                            is_remote="remote" in loc_display.lower() or "remote" in title.lower(),
                            job_type="Full-time",
                            salary_range=salary_str,
                            url=job_url,
                            description_text=desc,
                            posted_at=datetime.now(timezone.utc),
                        )
                        results.append(job)
        except Exception as exc:
            logger.error(f"Failed to fetch jobs from Adzuna API: {exc}")

        return results[:limit]

    async def _fetch_from_public_feed(
        self,
        keywords: list[str],
        hours_back: int,
        limit: int,
    ) -> list[JobCreate]:
        """Public fallback job discovery feed (RemoteOK public API)."""
        url = "https://remoteok.com/api"
        headers = {"User-Agent": "ApplAI-Job-Copilot/1.0"}
        results: list[JobCreate] = []

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(url, headers=headers)
                if response.status_code == 200:
                    items = response.json()
                    # Skip index 0 if metadata object
                    job_items = [i for i in items if isinstance(i, dict) and "company" in i]
                    
                    for item in job_items:
                        company_name = item.get("company", "Unknown")
                        title = item.get("position", "Software Engineer")
                        tags = item.get("tags", [])
                        job_url = item.get("url", "")
                        desc = item.get("description", "")
                        salary_min = item.get("salary_min")
                        salary_max = item.get("salary_max")
                        salary_str = f"${salary_min:,} - ${salary_max:,}" if salary_min and salary_max else None

                        fp = generate_job_fingerprint(company_name, title, "Remote")
                        
                        job = JobCreate(
                            provider_name="remoteok_feed",
                            external_id=str(item.get("id", fp)),
                            fingerprint=fp,
                            title=title,
                            company_name=company_name,
                            location="Remote",
                            is_remote=True,
                            job_type="Full-time",
                            salary_range=salary_str,
                            url=job_url,
                            description_text=desc if len(desc) > 50 else f"Role: {title} at {company_name}. Skills: {', '.join(tags)}",
                            required_skills=tags[:5],
                            tech_stack=tags[:8],
                            posted_at=datetime.now(timezone.utc),
                        )
                        results.append(job)
        except Exception as exc:
            logger.error(f"Failed to fetch jobs from public RemoteOK feed: {exc}")

        return results[:limit]
