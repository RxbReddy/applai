import pytest
from backend.providers.implementations.adzuna_job_provider import AdzunaJobProvider
from backend.utils.dedup import generate_job_fingerprint


@pytest.mark.asyncio
async def test_adzuna_job_provider_public_fallback():
    provider = AdzunaJobProvider()
    jobs = await provider.fetch_jobs(
        keywords=["Software Engineer"],
        locations=["Remote"],
        hours_back=6,
        limit=5,
    )
    assert len(jobs) > 0
    first_job = jobs[0]
    assert first_job.title != ""
    assert first_job.company_name != ""
    assert len(first_job.fingerprint) == 64


def test_job_fingerprint_generation():
    fp1 = generate_job_fingerprint("Stripe Inc.", "Senior Staff Backend Engineer", "San Francisco")
    fp2 = generate_job_fingerprint("Stripe", "Senior Staff Backend Engineer", "San Francisco")
    # Due to company normalization, "Stripe Inc." and "Stripe" generate identical fingerprints
    assert fp1 == fp2
