from typing import Any
from backend.agents.base_agent import BaseAgent


class ATSAgent(BaseAgent):
    """Agent responsible for ATS keyword gap analysis and truth-preserving suggestions."""

    async def execute(self, master_resume: str, job_description: str) -> dict[str, Any]:
        prompt = self.render_prompt("ats_analysis.j2", master_resume=master_resume, job_description=job_description)
        return await self.ai_provider.generate_structured_json(
            prompt=prompt,
            schema=dict,
            system_instruction="You are an ATS compliance auditor. Never invent skills or experience. Only optimize truthful phrasing."
        )
