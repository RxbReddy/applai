from pydantic import BaseModel


class AnalyticsSummaryResponse(BaseModel):
    jobs_found: int
    jobs_ranked: int
    average_match_score: float
    average_ats_score: float
    companies_researched: int
    applications_prepared: int
    pipeline_health: str
    top_technology_trends: list[dict]
