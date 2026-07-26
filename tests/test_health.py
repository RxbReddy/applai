import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_check_endpoint(async_client: AsyncClient):
    response = await async_client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data


@pytest.mark.asyncio
async def test_pipeline_trigger_endpoint(async_client: AsyncClient):
    response = await async_client.post(
        "/api/v1/pipeline/trigger",
        json={"search_hours": 6, "force_expanded": False}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "COMPLETED"
    assert data["jobs_found"] > 0
