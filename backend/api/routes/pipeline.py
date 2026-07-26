from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.engine import get_db
from backend.api.dependencies import get_current_user
from backend.models.user import User
from backend.services.pipeline_service import PipelineService
from backend.schemas.pipeline import PipelineTriggerRequest, PipelineRunResponse
from backend.repositories.pipeline_repository import PipelineRepository

router = APIRouter(prefix="/pipeline", tags=["Pipeline"])


@router.post("/trigger", response_model=PipelineRunResponse)
async def trigger_pipeline(
    request: PipelineTriggerRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = PipelineService(db)
    run = await service.execute_scheduled_run(
        user_id=current_user.id,
        initial_search_hours=request.search_hours or 6,
        force_expanded=request.force_expanded,
    )
    return run


@router.get("/status/latest", response_model=PipelineRunResponse | None)
async def get_latest_pipeline_status(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    repo = PipelineRepository(db)
    return await repo.get_latest_user_run(user_id=current_user.id)
