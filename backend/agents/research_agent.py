"""
Company Research Agent.
Pipeline: website scrape → AI structured profile → return dict.
"""
from typing import Any, Optional
from backend.agents.base_agent import BaseAgent
from backend.utils.scraper import scrape_company_website, extract_domain_from_name
from backend.utils.logger import logger


class CompanyResearchAgent(BaseAgent):
    """
    Researches a company and produces a structured intelligence profile.

    Execution order:
    1. Attempt to scrape company website for fresh content.
    2. Render the company_research.j2 prompt with name + scraped content.
    3. Ask AI provider to generate structured JSON profile.
    4. Return the dict.
    """

    async def execute(
        self,
        company_name: str,
        website_url: Optional[str] = None,
        domain: Optional[str] = None,
    ) -> dict[str, Any]:
        # Determine URL to scrape
        scrape_url = website_url or (
            f"https://{domain}" if domain else extract_domain_from_name(company_name)
        )

        website_content: Optional[str] = None
        if scrape_url:
            logger.info(f"Scraping {scrape_url} for company intelligence: {company_name}")
            website_content = await scrape_company_website(scrape_url)
            if website_content:
                logger.info(f"Successfully scraped {len(website_content)} chars for {company_name}")
            else:
                logger.info(f"Scrape returned no content for {company_name}, relying on AI knowledge")

        # Render structured prompt
        prompt = self.render_prompt(
            "company_research.j2",
            company_name=company_name,
            domain=domain or scrape_url,
            website_content=website_content,
        )

        result = await self.ai_provider.generate_structured_json(
            prompt=prompt,
            schema=dict,
            system_instruction=(
                "You are a meticulous corporate intelligence analyst. "
                "Produce factual, structured JSON profiles of technology companies. "
                "Never fabricate specific metrics. Use null for unknown values."
            ),
        )

        logger.info(f"Company research complete for '{company_name}': {list(result.keys())}")
        return result
