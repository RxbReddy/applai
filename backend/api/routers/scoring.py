"""
Scoring API Router.
Endpoints:
  - POST /api/v1/jobs/{job_id}/score  (trigger scoring, return MatchScore)
  - GET  /api/v1/jobs/{job_id}/score  (retrieve cached score)
  - GET  /api/v1/jobs/scored          (list all scored jobs for current user)
"""
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.engine import get_db
from backend.api.dependencies import get_current_user
from backend.models.user import User
from backend.schemas.scoring import MatchScore
from backend.services.scoring_service import ScoringService

router = APIRouter(prefix="/jobs", tags=["Scoring"])


@router.get("/scored", response_model=list[MatchScore])
async def list_scored_jobs(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Lists all scored jobs for the current user with pagination."""
    service = ScoringService(db)
    return await service.get_user_scored_jobs(user_id=current_user.id, skip=skip, limit=limit)


@router.post("/{job_id}/score", response_model=MatchScore)
async def score_job(
    job_id: str,
    force_refresh: bool = Query(False, description="Force re-scoring ignoring 24h cache"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Triggers job match scoring for a given job and returns MatchScore."""
    service = ScoringService(db)
    try:
        return await service.score_job(
            job_id=job_id, user_id=current_user.id, force_refresh=force_refresh
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))


@router.get("/{job_id}/score", response_model=MatchScore)
async def get_job_score(
    job_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Retrieves cached match score for a given job."""
    service = ScoringService(db)
    score = await service.get_cached_score(job_id=job_id, user_id=current_user.id)
    if not score:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Score not found for job '{job_id}'",
        )
    return score
