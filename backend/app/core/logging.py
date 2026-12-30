import logging
from typing import Any

from app.core.config import get_settings


def configure_logging() -> None:
    """Configure application-wide structured-style logging."""
    settings = get_settings()
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)


def format_log_context(**fields: Any) -> str:
    """Format safe operational context fields (never pass raw PII/CustomerID)."""
    parts = [f"{k}={v}" for k, v in fields.items() if v is not None]
    return " ".join(parts)
