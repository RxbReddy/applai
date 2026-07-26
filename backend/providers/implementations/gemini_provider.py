"""
Google Gemini AI Provider — Real implementation using the google-genai SDK.
Supports:
  - Text generation (Gemini 2.0 Flash for speed/cost)
  - Structured JSON output via prompt engineering + JSON parsing
  - Configurable model selection per task tier
"""
import json
import re
from typing import Any, Optional
from backend.config.settings import settings
from backend.providers.base.ai_provider import AbstractAIProvider
from backend.utils.logger import logger


class GeminiAIProvider(AbstractAIProvider):
    """Google Gemini AI Provider — real implementation using google-genai SDK."""

    FAST_MODEL = "gemini-2.0-flash"
    QUALITY_MODEL = "gemini-2.5-pro"

    def __init__(self, api_key: Optional[str] = None, use_quality_model: bool = False):
        self.api_key = api_key or settings.GEMINI_API_KEY
        self.model_name = self.QUALITY_MODEL if use_quality_model else self.FAST_MODEL
        self._client = None

        if not self.api_key:
            logger.warning("GeminiAIProvider: No API key configured. Calls will fail.")

    def _get_client(self):
        """Lazily initializes the Gemini client."""
        if self._client is None:
            try:
                from google import genai
                self._client = genai.Client(api_key=self.api_key)
            except ImportError:
                raise RuntimeError(
                    "google-genai package not installed. Run: pip install google-genai"
                )
        return self._client

    @property
    def provider_name(self) -> str:
        return "gemini"

    async def generate_text(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.2,
    ) -> str:
        """Generates raw text via Gemini, injecting system instruction as preamble."""
        try:
            client = self._get_client()
            full_prompt = f"{system_instruction}\n\n{prompt}" if system_instruction else prompt

            # google-genai SDK is sync; run in thread pool for async compatibility
            import asyncio
            response = await asyncio.get_event_loop().run_in_executor(
                None,
                lambda: client.models.generate_content(
                    model=self.model_name,
                    contents=full_prompt,
                )
            )
            result = response.text or ""
            logger.info(f"Gemini generate_text: {len(result)} chars, model={self.model_name}")
            return result
        except Exception as exc:
            logger.error(f"Gemini generate_text failed: {exc}")
            raise

    async def generate_structured_json(
        self,
        prompt: str,
        schema: type,
        system_instruction: Optional[str] = None,
    ) -> dict[str, Any]:
        """
        Generates a structured JSON object.
        Instructs Gemini to return valid JSON inside a ```json block,
        then parses and returns as a dict.
        """
        json_instruction = (
            "You MUST respond with ONLY valid JSON. "
            "No prose, no explanations, no markdown outside of one ```json block. "
            "Your entire response must be parseable JSON."
        )
        combined_system = f"{system_instruction}\n\n{json_instruction}" if system_instruction else json_instruction
        full_prompt = f"{combined_system}\n\n{prompt}\n\nRespond with ONLY valid JSON:"

        try:
            raw_text = await self.generate_text(prompt=full_prompt, temperature=0.1)

            # Extract JSON from ```json ... ``` block if present
            json_match = re.search(r"```(?:json)?\s*([\s\S]+?)\s*```", raw_text)
            if json_match:
                raw_text = json_match.group(1)

            # Strip any leading/trailing non-JSON characters
            raw_text = raw_text.strip()
            if raw_text.startswith("{") or raw_text.startswith("["):
                result = json.loads(raw_text)
                return result if isinstance(result, dict) else {"data": result}
            else:
                logger.warning(f"Gemini returned non-JSON response: {raw_text[:200]}")
                return {}

        except json.JSONDecodeError as exc:
            logger.error(f"Gemini JSON parsing failed: {exc}. Raw: {raw_text[:300]}")
            return {}
        except Exception as exc:
            logger.error(f"Gemini generate_structured_json failed: {exc}")
            raise
