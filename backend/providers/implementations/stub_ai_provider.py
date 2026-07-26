from typing import Any
from backend.providers.base.ai_provider import AbstractAIProvider


class StubAIProvider(AbstractAIProvider):
    """Stub AI Provider returning structured mock data for rapid offline development."""

    @property
    def provider_name(self) -> str:
        return "stub"

    async def generate_text(
        self,
        prompt: str,
        system_instruction: str | None = None,
        temperature: float = 0.2,
    ) -> str:
        return f"[STUB AI RESPONSE] Received prompt length {len(prompt)}. System instruction: {system_instruction}"

    async def generate_structured_json(
        self,
        prompt: str,
        schema: type,
        system_instruction: str | None = None,
    ) -> dict[str, Any]:
        prompt_lower = prompt.lower()

        # Match score / candidate evaluation stub (check first because scoring prompts may reference company research)
        if "score" in prompt_lower or "match" in prompt_lower or "evaluat" in prompt_lower or "candidate profile" in prompt_lower:
            has_culture = (
                "company intelligence & culture research:" in prompt_lower
                or "engineering culture" in prompt_lower
            )
            dimensions = [
                {
                    "dimension": "skills_overlap",
                    "score": 90.0,
                    "weight": 0.30,
                    "reasoning": "Strong match in required technical skills (Python, FastAPI, AsyncIO).",
                },
                {
                    "dimension": "experience_level_fit",
                    "score": 85.0,
                    "weight": 0.25,
                    "reasoning": "Candidate experience fits the senior role requirements.",
                },
            ]
            if has_culture:
                dimensions.append({
                    "dimension": "company_culture_fit",
                    "score": 80.0,
                    "weight": 0.20,
                    "reasoning": "High alignment with engineering values and autonomous working style.",
                })
            dimensions.extend([
                {
                    "dimension": "salary_alignment",
                    "score": 80.0,
                    "weight": 0.15,
                    "reasoning": "Expected compensation aligns with provided job salary bounds.",
                },
                {
                    "dimension": "location_flexibility",
                    "score": 85.0,
                    "weight": 0.10,
                    "reasoning": "Remote preferences align perfectly with position layout.",
                },
            ])
            total_weight = sum(d["weight"] for d in dimensions)
            weighted_sum = sum(d["score"] * d["weight"] for d in dimensions)
            total_score = round(weighted_sum / total_weight, 1)

            return {
                "total_score": total_score,
                "recommendation": "strong_apply" if total_score >= 80 else "apply",
                "dimensions": dimensions,
                "overall_score": total_score,
                "confidence": 0.95,
                "skills_score": 90.0,
                "experience_score": 85.0,
                "industry_score": 92.0,
                "tech_stack_score": 95.0,
                "culture_score": 80.0 if has_culture else 0.0,
                "score_breakdown": {
                    "matched_skills": ["Python", "FastAPI", "AsyncIO", "Docker"],
                    "missing_skills": ["Kubernetes"],
                    "experience_alignment": "Exceeds required experience target.",
                },
                "reasoning": "Strong match in core tech stack (Python/FastAPI) and system design experience.",
            }

        # Company research stub
        if "company" in prompt_lower or "research" in prompt_lower:
            return {
                "mission": "To accelerate human developer capabilities through agentic AI systems.",
                "vision": "Empower every software builder with intelligent copilot teams.",
                "products_services": ["AI Platform", "Developer Copilots", "Cloud Automation"],
                "engineering_culture": "Fast-paced, async-first, high autonomy, obsession with code quality.",
                "tech_stack": ["Python", "FastAPI", "React", "TypeScript", "PostgreSQL", "Docker"],
                "ai_adoption": "High (Core product focus)",
                "hiring_trends": "Expanding backend and AI infrastructure teams.",
            }

        # ATS report stub
        if "ats" in prompt_lower:
            return {
                "ats_score": 85.0,
                "matched_keywords": ["Python", "FastAPI", "API Design", "Distributed Systems"],
                "missing_keywords": ["AsyncIO", "Docker", "PyTorch"],
                "suggested_improvements": [
                    "Reorder skills section to place Python and FastAPI at top.",
                    "Elaborate on async concurrent pipeline experience in primary job bullet.",
                ],
                "confidence": 0.92,
            }

        # Fallback empty JSON response
        return {"status": "stub_success", "message": "Generic stub JSON payload"}
