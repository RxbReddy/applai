from abc import ABC, abstractmethod
from typing import Any
from backend.schemas.job import JobCreate


class AbstractJobProvider(ABC):
    """Abstract interface for multi-provider Job Search (LinkedIn, Indeed, Adzuna, Greenhouse, etc.)"""

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Name of the job provider."""
        pass

    @abstractmethod
    async def fetch_jobs(
        self,
        keywords: list[str],
        locations: list[str],
        hours_back: int = 6,
        limit: int = 100,
    ) -> list[JobCreate]:
        """Fetch raw jobs posted within the given hours window and normalize to JobCreate schema."""
        pass
