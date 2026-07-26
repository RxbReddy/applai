from abc import ABC, abstractmethod
from typing import Any
import jinja2
from backend.providers.base.ai_provider import AbstractAIProvider
from backend.providers.factory import ProviderFactory
from backend.utils.logger import logger


class BaseAgent(ABC):
    """Abstract Base Agent managing prompt rendering, AI provider calls, and retries."""

    def __init__(self, ai_provider: AbstractAIProvider | None = None):
        self.ai_provider = ai_provider or ProviderFactory.get_ai_provider()
        self.jinja_env = jinja2.Environment(
            loader=jinja2.FileSystemLoader("backend/prompts"),
            autoescape=False,
        )

    def render_prompt(self, template_name: str, **kwargs: Any) -> str:
        """Renders prompt using Jinja2 templates."""
        try:
            template = self.jinja_env.get_template(template_name)
            return template.render(**kwargs)
        except Exception as exc:
            logger.warning(f"Could not load Jinja template '{template_name}'. Falling back to formatted string. Error: {exc}")
            return f"Prompt for kwargs: {kwargs}"
