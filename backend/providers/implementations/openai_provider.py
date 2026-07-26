from typing import Any
from backend.config.settings import settings
from backend.providers.base.ai_provider import AbstractAIProvider
from backend.utils.logger import logger


class OpenAIProvider(AbstractAIProvider):
    """OpenAI API Provider integration skeleton."""

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or settings.OPENAI_API_KEY
        if not self.api_key:
            logger.warning("OpenAI provider initialized without API key.")

    @property
    def provider_name(self) -> str:
        return "openai"

    async def generate_text(
        self,
        prompt: str,
        system_instruction: str | None = None,
        temperature: float = 0.2,
    ) -> str:
        # TODO: Milestone 3 - Complete OpenAI SDK integration
        logger.info(f"OpenAI Provider generate_text stub called (prompt len: {len(prompt)})")
        return f"[OPENAI PROVIDER STUB] Response to prompt length {len(prompt)}"

    async def generate_structured_json(
        self,
        prompt: str,
        schema: type,
        system_instruction: str | None = None,
    ) -> dict[str, Any]:
        # TODO: Milestone 3 - Complete OpenAI structured outputs integration
        logger.info(f"OpenAI Provider generate_structured_json stub called for schema {schema}")
        return {"status": "openai_stub_structured_response"}
