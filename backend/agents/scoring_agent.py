from typing import Any
from backend.agents.base_agent import BaseAgent


class JobScoringAgent(BaseAgent):
    """Agent responsible for calculating multi-dimensional Job Match Scores (0-100)."""

    async def execute(self, master_resume: str, job_description: str, company_profile: dict | None = None) -> dict[str, Any]:
        prompt = self.render_prompt(
            "job_scoring.j2",
            master_resume=master_resume,
            job_description=job_description,
            company_profile=company_profile,
        )
        return await self.ai_provider.generate_structured_json(
            prompt=prompt,
            schema=dict,
            system_instruction="You are an unbiased technical recruiter evaluating job fit based on objective criteria."
        )
