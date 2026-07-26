from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class PipelineTriggerRequest(BaseModel):
    search_hours: Optional[int] = 6
    force_expanded: bool = False


class PipelineRunResponse(BaseModel):
    id: str
    user_id: str
    status: str
    current_stage: str
    search_window_hours: int
    jobs_found: int
    jobs_ranked: int
    companies_researched: int
    materials_prepared: int
    tokens_used: int
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
