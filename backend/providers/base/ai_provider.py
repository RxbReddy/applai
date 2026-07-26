from abc import ABC, abstractmethod
from typing import Any


class AbstractAIProvider(ABC):
    """Abstract interface for AI Providers (Gemini, OpenAI, Claude, Local Models, Stub)"""

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Name of the AI provider."""
        pass

    @abstractmethod
    async def generate_text(
        self,
        prompt: str,
        system_instruction: str | None = None,
        temperature: float = 0.2,
    ) -> str:
        """Generates raw text response."""
        pass

    @abstractmethod
    async def generate_structured_json(
        self,
        prompt: str,
        schema: type,
        system_instruction: str | None = None,
    ) -> dict[str, Any]:
        """Generates structured output validated against a Pydantic schema or structure."""
        pass
