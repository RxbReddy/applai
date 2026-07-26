from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.engine import get_db
from backend.api.dependencies import get_current_user
from backend.models.user import User
from backend.schemas.analytics import AnalyticsSummaryResponse

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/summary", response_model=AnalyticsSummaryResponse)
async def get_analytics_summary(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # Stub aggregate metrics for foundation
    return AnalyticsSummaryResponse(
        jobs_found=142,
        jobs_ranked=89,
        average_match_score=84.2,
        average_ats_score=81.5,
        companies_researched=34,
        applications_prepared=18,
        pipeline_health="Optimal",
        top_technology_trends=[
            {"name": "Python 3.12", "count": 88},
            {"name": "FastAPI", "count": 64},
            {"name": "Next.js", "count": 52},
            {"name": "PostgreSQL", "count": 48},
            {"name": "Docker", "count": 42},
        ],
    )
