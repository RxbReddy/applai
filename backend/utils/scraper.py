"""
Web scraper utility for extracting company intelligence from public websites.
Uses httpx for async HTTP fetching and BeautifulSoup for HTML parsing.
Never stores raw HTML — extracts only meaningful text signals.
"""
import re
from typing import Optional
import httpx
from bs4 import BeautifulSoup
from backend.utils.logger import logger


# Noise selectors to strip from scraped pages
_NOISE_TAGS = {"script", "style", "nav", "footer", "header", "noscript", "iframe", "svg"}

_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ApplAI-Copilot/1.0; +https://applai.local)",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}


async def scrape_company_website(url: str, max_chars: int = 8000) -> Optional[str]:
    """
    Fetches and extracts meaningful text from a company's website.
    Returns cleaned text capped at max_chars for downstream AI consumption.
    Returns None if the site is unreachable or blocked.
    """
    if not url.startswith("http"):
        url = f"https://{url}"

    try:
        async with httpx.AsyncClient(
            timeout=10.0,
            follow_redirects=True,
            headers=_HEADERS,
        ) as client:
            response = await client.get(url)
            if response.status_code != 200:
                logger.warning(f"Non-200 response ({response.status_code}) fetching {url}")
                return None

            soup = BeautifulSoup(response.text, "html.parser")

            # Strip noisy elements
            for tag in soup(_NOISE_TAGS):
                tag.decompose()

            # Extract meaningful text blocks
            text_blocks = []
            for tag in soup.find_all(["h1", "h2", "h3", "p", "li", "blockquote", "span"]):
                text = tag.get_text(separator=" ", strip=True)
                if len(text) > 20:
                    text_blocks.append(text)

            raw_text = "\n".join(text_blocks)

            # Collapse excessive whitespace
            cleaned = re.sub(r"\n{3,}", "\n\n", raw_text).strip()

            if len(cleaned) > max_chars:
                cleaned = cleaned[:max_chars] + "\n[...truncated]"

            logger.info(f"Scraped {len(cleaned)} characters from {url}")
            return cleaned if len(cleaned) > 100 else None

    except Exception as exc:
        logger.warning(f"Failed to scrape company website {url}: {exc}")
        return None


def extract_domain_from_name(company_name: str) -> Optional[str]:
    """
    Attempts to infer the most probable company website domain from a name.
    Used when no explicit URL is provided.
    """
    clean = company_name.lower().strip()
    clean = re.sub(r"[^a-z0-9 ]", "", clean)
    clean = re.sub(r"\s+", "", clean)
    if clean:
        return f"https://www.{clean}.com"
    return None
