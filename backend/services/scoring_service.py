"""
Job Match Scoring Service.

Responsibilities:
  - Coordinate job scoring workflow between Job, Company, and User data.
  - Run ScoringAgent with candidate profile, job description, and cached company intelligence.
  - Provide 24-hour caching / idempotency for job match scores.
  - Support fallbacks when company research is missing.
"""
from datetime import datetime, timezone, timedelta
from typing import Optional, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from backend.models.job import Job
from backend.models.company import Company
from backend.models.user import User
from backend.models.resume import ResumeVersion
from backend.models.scoring import JobScore

from backend.repositories.job_repository import JobRepository
from backend.repositories.company_repository import CompanyRepository
from backend.repositories.score_repository import ScoreRepository

from backend.agents.scoring_agent import ScoringAgent
from backend.schemas.scoring import MatchScore, DimensionScore
from backend.providers.factory import ProviderFactory
from backend.utils.logger import logger
from backend.utils.normalizer import canonical_company_key


class ScoringService:
    CACHE_TTL_HOURS = 24

    def __init__(self, db: AsyncSession, ai_provider: Optional[Any] = None):
        self.db = db
        self.job_repo = JobRepository(db)
        self.company_repo = CompanyRepository(db)
        self.score_repo = ScoreRepository(db)
        self.ai_provider = ai_provider or ProviderFactory.get_ai_provider()

    def _is_cache_valid(self, score: JobScore) -> bool:
        """Returns True if score exists and is less than 24 hours old."""
        updated_at = score.updated_at or score.created_at
        if not updated_at:
            return False
        if updated_at.tzinfo is None:
            updated_at = updated_at.replace(tzinfo=timezone.utc)
        cutoff = datetime.now(timezone.utc) - timedelta(hours=self.CACHE_TTL_HOURS)
        return updated_at >= cutoff

    def _orm_to_match_score(self, score: JobScore) -> MatchScore:
        dimensions = [
            DimensionScore(
                dimension=d["dimension"],
                score=float(d["score"]),
                weight=float(d["weight"]),
                reasoning=d.get("reasoning", ""),
            )
            for d in score.dimensions
        ]
        created_at = score.created_at or datetime.now(timezone.utc)
        if created_at.tzinfo is None:
            created_at = created_at.replace(tzinfo=timezone.utc)

        return MatchScore(
            job_id=score.job_id,
            user_id=score.user_id,
            total_score=score.total_score,
            dimensions=dimensions,
            recommendation=score.recommendation,
            created_at=created_at,
        )

    async def get_cached_score(self, job_id: str, user_id: str) -> Optional[MatchScore]:
        score = await self.score_repo.get_by_job_and_user(job_id, user_id)
        if score:
            return self._orm_to_match_score(score)
        return None

    async def get_user_scored_jobs(
        self, user_id: str, skip: int = 0, limit: int = 50
    ) -> list[MatchScore]:
        scores = await self.score_repo.get_user_scores(user_id, skip=skip, limit=limit)
        return [self._orm_to_match_score(s) for s in scores]

    async def score_job(
        self, job_id: str, user_id: str, force_refresh: bool = False
    ) -> MatchScore:
        # 1. Fetch job
        job = await self.job_repo.get_by_id(job_id)
        if not job:
            raise ValueError(f"Job with ID '{job_id}' not found")

        # 2. Check 24-hour cache idempotency
        existing_score = await self.score_repo.get_by_job_and_user(job_id, user_id)
        if existing_score and not force_refresh and self._is_cache_valid(existing_score):
            logger.info(f"Returning cached MatchScore for job '{job_id}' (user='{user_id}')")
            return self._orm_to_match_score(existing_score)

        # 3. Fetch company intelligence (if available)
        company_research: Optional[dict[str, Any]] = None
        company: Optional[Company] = None

        if job.company_id:
            company = await self.company_repo.get_by_id(job.company_id)
        elif job.company_name:
            key = canonical_company_key(job.company_name)
            company = await self.company_repo.get_by_canonical_key(key)

        if company:
            company_research = company.raw_intelligence or {
                "name": company.name,
                "mission": company.mission,
                "engineering_culture": company.engineering_culture,
                "tech_stack": company.tech_stack,
                "ai_adoption": company.ai_adoption,
            }

        # 4. Fetch candidate profile
        candidate_profile: dict[str, Any] = {}
        resume_stmt = select(ResumeVersion).where(
            ResumeVersion.user_id == user_id, ResumeVersion.is_master == True
        )
        resume_res = await self.db.execute(resume_stmt)
        resume = resume_res.scalars().first()

        if resume and resume.parsed_profile:
            candidate_profile = resume.parsed_profile
        elif resume and resume.raw_text:
            candidate_profile = {"raw_resume": resume.raw_text}
        else:
            # Fallback developer profile if no resume uploaded yet
            candidate_profile = {
                "skills": [
                    "Python",
                    "FastAPI",
                    "AsyncIO",
                    "React",
                    "Next.js",
                    "TypeScript",
                    "PostgreSQL",
                    "Docker",
                ],
                "years_of_experience": 5,
                "preferred_location": "Remote",
                "target_role": job.title,
            }

        # 5. Run ScoringAgent
        agent = ScoringAgent(ai_provider=self.ai_provider)
        agent_result = await agent.execute(
            job_description=job.description_text,
            candidate_profile=candidate_profile,
            company_research=company_research,
        )

        now = datetime.now(timezone.utc)
        total_score = float(agent_result.get("total_score", 70.0))
        recommendation = agent_result.get("recommendation", "consider")
        raw_dimensions = agent_result.get("dimensions", [])

        # Format dimension dicts
        dimensions_data = [
            {
                "dimension": d["dimension"],
                "score": float(d["score"]),
                "weight": float(d["weight"]),
                "reasoning": d.get("reasoning", ""),
            }
            for d in raw_dimensions
        ]

        # 6. Save or update DB record
        if existing_score:
            existing_score.total_score = total_score
            existing_score.dimensions = dimensions_data
            existing_score.recommendation = recommendation
            existing_score.updated_at = now
            saved_score = await self.score_repo.update(existing_score)
        else:
            new_score = JobScore(
                job_id=job_id,
                user_id=user_id,
                total_score=total_score,
                dimensions=dimensions_data,
                recommendation=recommendation,
                created_at=now,
                updated_at=now,
            )
            saved_score = await self.score_repo.create(new_score)

        return self._orm_to_match_score(saved_score)
