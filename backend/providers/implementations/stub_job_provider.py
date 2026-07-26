from datetime import datetime, timezone
from backend.providers.base.job_provider import AbstractJobProvider
from backend.schemas.job import JobCreate
from backend.utils.dedup import generate_job_fingerprint


class StubJobProvider(AbstractJobProvider):
    """Stub Job Provider returning synthetic high-quality job listings for development & testing."""

    @property
    def provider_name(self) -> str:
        return "stub"

    async def fetch_jobs(
        self,
        keywords: list[str],
        locations: list[str],
        hours_back: int = 6,
        limit: int = 100,
    ) -> list[JobCreate]:
        sample_jobs = [
            {
                "title": "Principal AI Systems Engineer",
                "company_name": "Antigravity AI",
                "location": "San Francisco, CA",
                "is_remote": True,
                "job_type": "Full-time",
                "salary_range": "$220,000 - $310,000",
                "url": "https://careers.antigravity.ai/jobs/principal-ai-systems",
                "description_text": "We are seeking a Principal AI Systems Engineer to lead building high-performance AI copilots. Must have expertise in Python, FastAPI, Async architectures, LLM orchestration, and distributed systems. Preferred experience with vector databases and GPU infrastructure.",
                "required_skills": ["Python", "FastAPI", "LLM Orchestration", "AsyncIO", "System Architecture"],
                "preferred_skills": ["Vector DBs", "Docker", "PyTorch", "Kubernetes"],
                "tech_stack": ["Python 3.12", "FastAPI", "PostgreSQL", "Docker", "Redis"],
                "experience_years_required": 8.0,
                "external_id": "stub_job_001",
            },
            {
                "title": "Senior Staff Backend Engineer",
                "company_name": "Stripe",
                "location": "Seattle, WA",
                "is_remote": True,
                "job_type": "Full-time",
                "salary_range": "$200,000 - $280,000",
                "url": "https://stripe.com/jobs/sr-staff-backend",
                "description_text": "Join Stripe's core infrastructure team building fault-tolerant financial settlement engines. Requirements: Python/Ruby/Go, high-concurrency systems, PostgreSQL, API design, and strict test automation practices.",
                "required_skills": ["Python", "SQL", "API Design", "Distributed Systems", "Testing"],
                "preferred_skills": ["Go", "PostgreSQL", "Stripe API"],
                "tech_stack": ["Python", "PostgreSQL", "gRPC", "Docker"],
                "experience_years_required": 7.0,
                "external_id": "stub_job_002",
            },
            {
                "title": "Lead Full Stack Engineer (Next.js & AI)",
                "company_name": "Vercel",
                "location": "Remote",
                "is_remote": True,
                "job_type": "Full-time",
                "salary_range": "$190,000 - $260,000",
                "url": "https://vercel.com/careers/lead-fullstack",
                "description_text": "Looking for a Lead Full Stack Engineer to innovate on AI agent dashboards. Strong mastery of Next.js 15 App Router, TypeScript, TailwindCSS, Server Actions, and real-time backend integrations.",
                "required_skills": ["TypeScript", "Next.js", "React", "TailwindCSS", "Node.js"],
                "preferred_skills": ["GraphQL", "Server-Sent Events", "WebSockets"],
                "tech_stack": ["Next.js 15", "TypeScript", "TailwindCSS", "FastAPI"],
                "experience_years_required": 6.0,
                "external_id": "stub_job_003",
            },
        ]

        results: list[JobCreate] = []
        for item in sample_jobs:
            fp = generate_job_fingerprint(
                company_name=item["company_name"],
                job_title=item["title"],
                location=item["location"]
            )
            job = JobCreate(
                provider_name=self.provider_name,
                external_id=item["external_id"],
                fingerprint=fp,
                title=item["title"],
                company_name=item["company_name"],
                location=item["location"],
                is_remote=item["is_remote"],
                job_type=item["job_type"],
                salary_range=item["salary_range"],
                url=item["url"],
                description_text=item["description_text"],
                required_skills=item["required_skills"],
                preferred_skills=item["preferred_skills"],
                tech_stack=item["tech_stack"],
                experience_years_required=item["experience_years_required"],
                posted_at=datetime.now(timezone.utc),
            )
            results.append(job)

        return results[:limit]
