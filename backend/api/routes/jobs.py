from typing import Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.engine import get_db
from backend.api.dependencies import get_current_user
from backend.models.user import User
from backend.services.job_service import JobService
from backend.schemas.job import JobResponse

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.get("", response_model=list[JobResponse])
async def list_jobs(
    q: Optional[str] = Query(None, description="Search keywords or title"),
    company: Optional[str] = Query(None, description="Filter by company name"),
    remote_only: Optional[bool] = Query(False, description="Filter for remote jobs"),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = JobService(db)
    return await service.get_user_jobs(
        user_id=current_user.id,
        query=q,
        company_name=company,
        remote_only=remote_only,
        skip=skip,
        limit=limit,
    )
