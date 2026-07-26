from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class CompanyBase(BaseModel):
    name: str
    domain: Optional[str] = None
    website_url: Optional[str] = None
    industry: Optional[str] = None


class CompanyCreate(CompanyBase):
    canonical_key: str


class CompanyResponse(CompanyBase):
    id: str
    canonical_key: str
    mission: Optional[str] = None
    vision: Optional[str] = None
    products_services: Optional[dict] = None
    engineering_culture: Optional[str] = None
    tech_stack: Optional[list[str]] = None
    ai_adoption: Optional[str] = None
    hiring_trends: Optional[str] = None
    last_researched_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
