from typing import Any, Optional
from backend.agents.base_agent import BaseAgent


class ATSAuditAgent(BaseAgent):
    """Stub agent for Milestone 5 ATS Resume Audit & Keyword Gap Analysis."""

    async def run(
        self,
        resume_text: str,
        job_description: str,
        target_role: Optional[str] = None,
    ) -> dict[str, Any]:
        """
        Executes ATS compliance audit against target job description.
        Returns parsed ATS report.
        """
        prompt = self.render_prompt(
            "ats_analysis.j2",
            resume_text=resume_text,
            job_description=job_description,
        )
        return await self.ai_provider.generate_structured_json(
            prompt=prompt,
            schema=dict,
            system_instruction="Analyze resume ATS compatibility and keyword density.",
        )
