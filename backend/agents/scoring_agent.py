"""
Job Match Scoring Agent.
Pipeline: Job description + Candidate profile + Company research → AI structured match score.
"""
from typing import Any, Optional
from backend.agents.base_agent import BaseAgent
from backend.utils.logger import logger


class ScoringAgent(BaseAgent):
    """
    Evaluates candidate profile against job requirements and company research
    to produce a structured Job Match Score.

    Execution order:
    1. Render the scoring.j2 prompt.
    2. Ask AI provider to generate structured JSON match evaluation.
    3. Calculate/verify weighted average total score and recommendation.
    4. Return the dict.
    """

    async def execute(
        self,
        job_description: str,
        candidate_profile: dict[str, Any],
        company_research: Optional[dict[str, Any]] = None,
    ) -> dict[str, Any]:
        logger.info("Rendering scoring prompt for job match evaluation...")

        prompt = self.render_prompt(
            "scoring.j2",
            job_description=job_description,
            candidate_profile=candidate_profile,
            company_research=company_research,
        )

        system_instruction = (
            "You are a strict, factual career match analyst. "
            "Evaluate candidate profile alignment against job descriptions and company culture. "
            "CRITICAL: Never fabricate or invent candidate experience or skills. "
            "If a skill is absent from the candidate profile, treat it as missing and score it low. "
            "Return valid JSON matching the exact specified schema."
        )

        result = await self.ai_provider.generate_structured_json(
            prompt=prompt,
            schema=dict,
            system_instruction=system_instruction,
        )

        # Normalize and calculate weighted total_score if needed
        dimensions = result.get("dimensions", [])
        if dimensions:
            total_weight = sum(d.get("weight", 0.0) for d in dimensions)
            if total_weight > 0:
                weighted_sum = sum(d.get("score", 0.0) * d.get("weight", 0.0) for d in dimensions)
                calculated_total = round(weighted_sum / total_weight, 1)
                result["total_score"] = calculated_total
            else:
                result["total_score"] = float(result.get("total_score", 0.0))

            total_score = result["total_score"]
            if total_score >= 80.0:
                rec = "strong_apply"
            elif total_score >= 65.0:
                rec = "apply"
            elif total_score >= 50.0:
                rec = "consider"
            else:
                rec = "skip"
            result["recommendation"] = rec

        logger.info(f"Job scoring complete. Total score: {result.get('total_score')} ({result.get('recommendation')})")
        return result
