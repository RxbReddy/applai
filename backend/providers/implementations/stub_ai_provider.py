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
            
        # Match score stub
        if "score" in prompt_lower or "match" in prompt_lower:
            return {
                "overall_score": 88.5,
                "confidence": 0.95,
                "skills_score": 90.0,
                "experience_score": 85.0,
                "industry_score": 92.0,
                "tech_stack_score": 95.0,
                "culture_score": 80.0,
                "score_breakdown": {
                    "matched_skills": ["Python", "FastAPI", "AsyncIO", "Docker"],
                    "missing_skills": ["Kubernetes"],
                    "experience_alignment": "Exceeds 7 years required experience target."
                },
                "reasoning": "Strong match in core tech stack (Python/FastAPI) and system design experience."
            }
            
        # ATS report stub
        if "ats" in prompt_lower:
            return {
                "ats_score": 85.0,
                "matched_keywords": ["Python", "FastAPI", "API Design", "Distributed Systems"],
                "missing_keywords": ["AsyncIO", "Docker", "PyTorch"],
                "suggested_improvements": [
                    "Reorder skills section to place Python and FastAPI at top.",
                    "Elaborate on async concurrent pipeline experience in primary job bullet."
                ],
                "confidence": 0.92
            }
            
        # Fallback empty JSON response
        return {"status": "stub_success", "message": "Generic stub JSON payload"}
