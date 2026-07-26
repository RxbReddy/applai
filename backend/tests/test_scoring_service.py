"""
Tests for ScoringService and ScoringAgent.
Includes: LLM mock tests, weighted average calculation, 24h caching idempotency,
and fallback handling when company research is missing.
"""
import pytest
from unittest.mock import AsyncMock

from backend.models.user import User
from backend.models.job import Job
from backend.services.scoring_service import ScoringService
from backend.providers.implementations.stub_ai_provider import StubAIProvider
from backend.schemas.scoring import MatchScore


@pytest.mark.asyncio
async def test_weighted_average_calculation():
    """Verify that ScoringAgent calculates total score as a weighted average."""
    from backend.agents.scoring_agent import ScoringAgent

    mock_provider = AsyncMock()
    mock_provider.generate_structured_json.return_value = {
        "total_score": 0.0,
        "recommendation": "consider",
        "dimensions": [
            {"dimension": "skills_overlap", "score": 90.0, "weight": 0.30, "reasoning": "Great skills."},
            {"dimension": "experience_level_fit", "score": 80.0, "weight": 0.25, "reasoning": "Fits level."},
            {"dimension": "company_culture_fit", "score": 70.0, "weight": 0.20, "reasoning": "Ok culture."},
            {"dimension": "salary_alignment", "score": 100.0, "weight": 0.15, "reasoning": "Good salary."},
            {"dimension": "location_flexibility", "score": 90.0, "weight": 0.10, "reasoning": "Remote option."}
        ]
    }

    agent = ScoringAgent(ai_provider=mock_provider)
    result = await agent.execute(
        job_description="Senior Python Dev",
        candidate_profile={"skills": ["Python", "FastAPI"]},
        company_research={"culture": "Async"},
    )

    # Weighted sum: 90*0.30 (27) + 80*0.25 (20) + 70*0.20 (14) + 100*0.15 (15) + 90*0.10 (9) = 85.0
    assert result["total_score"] == 85.0
    assert result["recommendation"] == "strong_apply"


@pytest.mark.asyncio
async def test_score_job_with_stub_provider(db_session):
    """Test full score_job service flow with stub AI provider."""
    user = User(
        id="user-test-100",
        email="testuser@applai.local",
        full_name="Test User",
        hashed_password="hash",
    )
    db_session.add(user)
    await db_session.flush()

    job = Job(
        id="job-test-100",
        user_id=user.id,
        provider_name="stub",
        external_id="ext-100",
        fingerprint="fp-100",
        title="Backend Engineer",
        company_name="Acme Corp",
        url="https://acme.com/job/100",
        description_text="We need Python and FastAPI engineers.",
    )
    db_session.add(job)
    await db_session.commit()

    service = ScoringService(db_session, ai_provider=StubAIProvider())
    score = await service.score_job(job_id=job.id, user_id=user.id)

    assert isinstance(score, MatchScore)
    assert score.job_id == job.id
    assert score.user_id == user.id
    assert score.total_score > 0
    assert len(score.dimensions) > 0


@pytest.mark.asyncio
async def test_fallback_missing_company_research(db_session):
    """Test scoring fallback when company research is missing."""
    user = User(
        id="user-test-101",
        email="testuser101@applai.local",
        full_name="Test User 101",
        hashed_password="hash",
    )
    db_session.add(user)

    job = Job(
        id="job-test-101",
        user_id=user.id,
        provider_name="stub",
        external_id="ext-101",
        fingerprint="fp-101",
        title="Frontend Engineer",
        company_name="Unknown Startup",
        url="https://unknown.com/job/101",
        description_text="React and Next.js developer needed.",
    )
    db_session.add(job)
    await db_session.commit()

    service = ScoringService(db_session, ai_provider=StubAIProvider())
    score = await service.score_job(job_id=job.id, user_id=user.id)

    assert isinstance(score, MatchScore)
    dim_names = [d.dimension for d in score.dimensions]
    assert "company_culture_fit" not in dim_names
    assert "skills_overlap" in dim_names


@pytest.mark.asyncio
async def test_caching_idempotency_within_24h(db_session):
    """Verify that scoring is cached and AI provider is not re-invoked within 24 hours."""
    user = User(
        id="user-test-102",
        email="testuser102@applai.local",
        full_name="Test User 102",
        hashed_password="hash",
    )
    db_session.add(user)

    job = Job(
        id="job-test-102",
        user_id=user.id,
        provider_name="stub",
        external_id="ext-102",
        fingerprint="fp-102",
        title="Full Stack Engineer",
        company_name="Tech Solutions",
        url="https://tech.com/job/102",
        description_text="Python and React position.",
    )
    db_session.add(job)
    await db_session.commit()

    mock_provider = AsyncMock()
    mock_provider.generate_structured_json.return_value = {
        "total_score": 80.0,
        "recommendation": "strong_apply",
        "dimensions": [
            {"dimension": "skills_overlap", "score": 80.0, "weight": 1.0, "reasoning": "Solid skills."}
        ]
    }

    service = ScoringService(db_session, ai_provider=mock_provider)

    # First call triggers agent
    score1 = await service.score_job(job_id=job.id, user_id=user.id)
    assert mock_provider.generate_structured_json.call_count == 1

    # Second call uses 24h cache (agent not called again)
    score2 = await service.score_job(job_id=job.id, user_id=user.id)
    assert mock_provider.generate_structured_json.call_count == 1
    assert score1.total_score == score2.total_score

    # Force refresh bypasses cache
    score3 = await service.score_job(job_id=job.id, user_id=user.id, force_refresh=True)
    assert mock_provider.generate_structured_json.call_count == 2


@pytest.mark.asyncio
async def test_score_job_not_found(db_session):
    """Verify ValueError is raised for non-existent job ID."""
    service = ScoringService(db_session, ai_provider=StubAIProvider())
    with pytest.raises(ValueError):
        await service.score_job(job_id="non-existent-id", user_id="user-1")
