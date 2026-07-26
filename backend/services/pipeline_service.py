"""
Pipeline orchestration service — core state machine.

Stage execution order:
  1. Search Jobs (6h initial window)
  2. Expand Search Window (→ 24h if < MIN_JOBS_THRESHOLD results)
  3. Aggregate, Normalize & Deduplicate Jobs
  4. Company Intelligence (research & cache each unique company)
  5. Scoring Placeholder (Milestone 4)
  6. Finalize & mark pipeline COMPLETED
"""
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession

from backend.config.settings import settings
from backend.models.pipeline_run import PipelineRun, PipelineStatus
from backend.repositories.pipeline_repository import PipelineRepository
from backend.services.job_service import JobService
from backend.services.company_service import CompanyService
from backend.providers.factory import ProviderFactory
from backend.utils.logger import logger


class PipelineService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.pipeline_repo = PipelineRepository(db)
        self.job_service = JobService(db)
        self.company_service = CompanyService(db)

    async def _update_stage(self, run: PipelineRun, stage: str) -> PipelineRun:
        run.current_stage = stage
        return await self.pipeline_repo.update(run)

    async def execute_scheduled_run(
        self,
        user_id: str,
        initial_search_hours: int = 6,
        force_expanded: bool = False,
    ) -> PipelineRun:
        """
        Executes the complete AI copilot pipeline as an idempotent state machine.
        Each stage updates the PipelineRun record for live status visibility.
        """
        run = PipelineRun(
            user_id=user_id,
            status=PipelineStatus.RUNNING,
            current_stage="Initializing",
            search_window_hours=initial_search_hours,
            execution_logs=[],
        )
        run = await self.pipeline_repo.create(run)
        logger.info(f"Pipeline run {run.id} started for user {user_id}")

        try:
            # ─────────────────────────────────────────────────
            # STAGE 1: Search Jobs
            # ─────────────────────────────────────────────────
            run = await self._update_stage(run, "Searching Jobs")
            job_provider = ProviderFactory.get_job_provider()
            logger.info(f"Using job provider: {job_provider.provider_name}")

            fetched_jobs = await job_provider.fetch_jobs(
                keywords=["Software Engineer", "Backend", "AI", "Full Stack", "Platform Engineer"],
                locations=["Remote", "San Francisco", "New York", "Seattle", "Austin"],
                hours_back=initial_search_hours,
            )

            # ─────────────────────────────────────────────────
            # STAGE 2: Expand Window if Insufficient Results
            # ─────────────────────────────────────────────────
            if len(fetched_jobs) < settings.MIN_JOBS_THRESHOLD and not force_expanded:
                logger.info(
                    f"Only {len(fetched_jobs)} jobs in {initial_search_hours}h window. "
                    f"Expanding to {settings.EXPANDED_SEARCH_HOURS}h."
                )
                run.search_window_hours = settings.EXPANDED_SEARCH_HOURS
                run = await self._update_stage(run, f"Expanding Search Window → {settings.EXPANDED_SEARCH_HOURS}h")

                fetched_jobs = await job_provider.fetch_jobs(
                    keywords=["Software Engineer", "Backend", "AI", "Full Stack", "Platform Engineer"],
                    locations=["Remote", "San Francisco", "New York", "Seattle", "Austin"],
                    hours_back=settings.EXPANDED_SEARCH_HOURS,
                )

            run.jobs_found = len(fetched_jobs)
            logger.info(f"Total jobs fetched: {run.jobs_found}")

            # ─────────────────────────────────────────────────
            # STAGE 3: Aggregate, Normalize & Deduplicate
            # ─────────────────────────────────────────────────
            run = await self._update_stage(run, "Normalizing & Deduplicating Jobs")

            saved_jobs = []
            for job_data in fetched_jobs:
                saved = await self.job_service.add_or_deduplicate_job(
                    user_id=user_id,
                    job_data=job_data,
                )
                if saved:
                    saved_jobs.append(saved)

            logger.info(f"New unique jobs stored: {len(saved_jobs)}")

            # ─────────────────────────────────────────────────
            # STAGE 4: Company Intelligence Research
            # ─────────────────────────────────────────────────
            run = await self._update_stage(run, "Researching Companies")

            # Collect unique company names from newly ingested jobs only
            seen_companies: set[str] = set()
            companies_researched = 0

            for job in saved_jobs:
                if job.company_name in seen_companies:
                    continue
                seen_companies.add(job.company_name)

                try:
                    company = await self.company_service.get_or_research_company(
                        company_name=job.company_name,
                    )
                    # Link job → company record
                    job.company_id = company.id
                    companies_researched += 1
                except Exception as exc:
                    logger.warning(
                        f"Company research failed for '{job.company_name}': {exc}"
                    )

            run.companies_researched = companies_researched

            # ─────────────────────────────────────────────────
            # STAGE 5: Scoring (Milestone 4 — placeholder)
            # ─────────────────────────────────────────────────
            run = await self._update_stage(run, "Scoring Opportunities")
            run.jobs_ranked = len(saved_jobs)
            # TODO: Milestone 4 — invoke JobScoringAgent per saved job

            # ─────────────────────────────────────────────────
            # FINALIZE
            # ─────────────────────────────────────────────────
            run.status = PipelineStatus.COMPLETED
            run.current_stage = "Completed"
            run = await self.pipeline_repo.update(run)
            logger.info(
                f"Pipeline run {run.id} completed. "
                f"jobs_found={run.jobs_found}, new={len(saved_jobs)}, "
                f"companies_researched={run.companies_researched}"
            )
            return run

        except Exception as exc:
            run.status = PipelineStatus.FAILED
            run.current_stage = "Failed"
            run.error_message = str(exc)
            await self.pipeline_repo.update(run)
            logger.error(f"Pipeline run {run.id} failed: {exc}", exc_info=True)
            raise
