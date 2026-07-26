"""
Tests for Company Intelligence — service caching, scraper, and research agent.
"""
import pytest
from unittest.mock import AsyncMock, patch
from datetime import datetime, timezone, timedelta

from backend.utils.normalizer import canonical_company_key, normalize_company_name
from backend.utils.scraper import scrape_company_website, extract_domain_from_name


# ─────────────────────────────────────────────────────────────────
# Normalizer & canonical key tests
# ─────────────────────────────────────────────────────────────────

def test_normalize_strips_corporate_suffixes():
    assert normalize_company_name("Stripe, Inc.") == "stripe"
    assert normalize_company_name("Vercel LLC") == "vercel"
    assert normalize_company_name("Anthropic Technologies") == "anthropic"
    assert normalize_company_name("OpenAI, Corp.") == "openai"


def test_canonical_key_prefers_domain():
    key = canonical_company_key("Stripe Inc.", domain="stripe.com")
    assert key == "domain:stripe.com"


def test_canonical_key_falls_back_to_name():
    key = canonical_company_key("Stripe Inc.")
    assert key == "name:stripe"


def test_canonical_key_normalizes_www():
    key = canonical_company_key("Vercel", domain="www.vercel.com")
    assert key == "domain:vercel.com"


# ─────────────────────────────────────────────────────────────────
# Scraper utility tests
# ─────────────────────────────────────────────────────────────────

def test_extract_domain_from_name():
    url = extract_domain_from_name("Stripe")
    assert url == "https://www.stripe.com"


def test_extract_domain_from_complex_name():
    url = extract_domain_from_name("Open AI")
    assert url == "https://www.openai.com"


@pytest.mark.asyncio
async def test_scrape_company_website_unreachable_returns_none():
    """Scraping an unreachable domain should return None gracefully."""
    result = await scrape_company_website("https://this-domain-does-not-exist-applai-test.xyz")
    assert result is None


# ─────────────────────────────────────────────────────────────────
# CompanyResearchAgent stub integration test
# ─────────────────────────────────────────────────────────────────

@pytest.mark.asyncio
async def test_research_agent_uses_stub_provider():
    from backend.providers.implementations.stub_ai_provider import StubAIProvider
    from backend.agents.research_agent import CompanyResearchAgent

    agent = CompanyResearchAgent(ai_provider=StubAIProvider())
    result = await agent.execute(company_name="Stripe", domain="stripe.com")

    # Stub provider returns a dict with known keys
    assert isinstance(result, dict)
    assert len(result) > 0
