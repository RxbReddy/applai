"""
Company API routes.
Provides listing, detail, and on-demand research trigger endpoints.
"""
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, Query
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.engine import get_db
from backend.api.dependencies import get_current_user
from backend.models.user import User
from backend.schemas.company import CompanyResponse
from backend.services.company_service import CompanyService

router = APIRouter(prefix="/companies", tags=["Companies"])


@router.get("", response_model=list[CompanyResponse])
async def list_companies(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Returns all researched company profiles, most recently updated first."""
    service = CompanyService(db)
    return await service.get_all_companies(skip=skip, limit=limit)


@router.get("/{company_id}", response_model=CompanyResponse)
async def get_company(
    company_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Returns a full company intelligence profile by ID."""
    service = CompanyService(db)
    company = await service.get_company_by_id(company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company


@router.post("/research", response_model=CompanyResponse)
async def trigger_company_research(
    company_name: str = Query(..., description="Company name to research"),
    domain: Optional[str] = Query(None, description="Optional domain override (e.g. stripe.com)"),
    website_url: Optional[str] = Query(None, description="Optional direct URL to scrape"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Triggers an on-demand company research pass.
    Useful for manually researching companies not yet in the pipeline.
    """
    service = CompanyService(db)
    return await service.get_or_research_company(
        company_name=company_name,
        domain=domain,
        website_url=website_url,
    )
