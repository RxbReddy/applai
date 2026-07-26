import asyncio
import functools
from typing import Callable, Any
from backend.utils.logger import logger


def async_retry(
    max_retries: int = 3,
    backoff_factor: float = 1.5,
    exceptions: tuple[type[BaseException], ...] = (Exception,),
):
    """Async retry decorator with exponential backoff."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> Any:
            delay = 1.0
            for attempt in range(1, max_retries + 1):
                try:
                    return await func(*args, **kwargs)
                except exceptions as exc:
                    if attempt == max_retries:
                        logger.error(
                            f"Operation {func.__name__} failed permanently after {max_retries} retries: {exc}"
                        )
                        raise
                    logger.warning(
                        f"Operation {func.__name__} failed (attempt {attempt}/{max_retries}). Retrying in {delay:.2f}s. Error: {exc}"
                    )
                    await asyncio.sleep(delay)
                    delay *= backoff_factor
        return wrapper
    return decorator
