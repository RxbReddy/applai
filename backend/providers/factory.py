from backend.config.settings import settings, AIProviderType, JobProviderType
from backend.providers.base.ai_provider import AbstractAIProvider
from backend.providers.base.job_provider import AbstractJobProvider
from backend.providers.implementations.stub_ai_provider import StubAIProvider
from backend.providers.implementations.stub_job_provider import StubJobProvider
from backend.providers.implementations.adzuna_job_provider import AdzunaJobProvider
from backend.providers.implementations.gemini_provider import GeminiAIProvider
from backend.providers.implementations.openai_provider import OpenAIProvider


class ProviderFactory:
    """Factory for instantiating concrete providers based on configuration."""

    @staticmethod
    def get_ai_provider(provider_type: str | None = None) -> AbstractAIProvider:
        selected = provider_type or settings.DEFAULT_AI_PROVIDER
        if selected == AIProviderType.GEMINI:
            return GeminiAIProvider()
        elif selected == AIProviderType.OPENAI:
            return OpenAIProvider()
        elif selected == AIProviderType.STUB:
            return StubAIProvider()
        else:
            return StubAIProvider()

    @staticmethod
    def get_job_provider(provider_type: str | None = None) -> AbstractJobProvider:
        selected = provider_type or settings.DEFAULT_JOB_PROVIDER
        if selected == JobProviderType.ADZUNA:
            return AdzunaJobProvider()
        elif selected == JobProviderType.STUB:
            return StubJobProvider()
        else:
            return AdzunaJobProvider()  # Default to Adzuna aggregator with fallback
