"""
Tests for Scoring API Endpoints.
Covers:
  - POST /api/v1/jobs/{job_id}/score
  - GET  /api/v1/jobs/{job_id}/score
  - GET  /api/v1/jobs/scored
"""
import pytest
from httpx import AsyncClient
from backend.models.user import User
from backend.models.job import Job
from backend.api.dependencies import DEV_USER_ID, DEV_USER_EMAIL


@pytest.mark.asyncio
async def test_scoring_api_endpoints(async_client: AsyncClient, db_session):
    user = User(
        id=DEV_USER_ID,
        email=DEV_USER_EMAIL,
        full_name="Principal Engineer",
        hashed_password="hash",
    )
    db_session.add(user)

    job = Job(
        id="job-api-test-1",
        user_id=DEV_USER_ID,
        provider_name="stub",
        external_id="ext-api-1",
        fingerprint="fp-api-1",
        title="Senior Python Architect",
        company_name="Innovate Corp",
        url="https://innovate.com/jobs/1",
        description_text="Building scalable microservices with FastAPI and async Python.",
    )
    db_session.add(job)
    await db_session.commit()

    # 1. GET /api/v1/jobs/job-api-test-1/score -> 404 before scoring
    res_get_404 = await async_client.get(f"/api/v1/jobs/{job.id}/score")
    assert res_get_404.status_code == 404

    # 2. POST /api/v1/jobs/job-api-test-1/score -> 200 OK MatchScore
    res_post = await async_client.post(f"/api/v1/jobs/{job.id}/score")
    assert res_post.status_code == 200
    data = res_post.json()
    assert data["job_id"] == job.id
    assert data["user_id"] == DEV_USER_ID
    assert "total_score" in data
    assert "dimensions" in data
    assert "recommendation" in data

    # 3. GET /api/v1/jobs/job-api-test-1/score -> 200 OK MatchScore
    res_get_200 = await async_client.get(f"/api/v1/jobs/{job.id}/score")
    assert res_get_200.status_code == 200
    assert res_get_200.json()["total_score"] == data["total_score"]

    # 4. GET /api/v1/jobs/scored -> 200 OK list with 1 item
    res_list = await async_client.get("/api/v1/jobs/scored")
    assert res_list.status_code == 200
    scored_list = res_list.json()
    assert isinstance(scored_list, list)
    assert len(scored_list) == 1
    assert scored_list[0]["job_id"] == job.id
