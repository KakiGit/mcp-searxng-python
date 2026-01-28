"""Logging helpers with basic redaction to avoid sensitive content."""

from __future__ import annotations

import json
import logging
import os
from typing import Any

SENSITIVE_FIELDS = {"query", "authorization", "api_key", "token", "secret"}


def setup_logging(level: str | None = None) -> None:
    """Configure basic logging if not already configured."""
    if level is None:
        level = os.getenv("LOG_LEVEL", "INFO")
    logging.basicConfig(level=level, format="%(message)s")


def get_logger(name: str = "mcp_searxng") -> logging.Logger:
    setup_logging()
    return logging.getLogger(name)


def _sanitize_fields(fields: dict[str, Any]) -> dict[str, Any]:
    sanitized: dict[str, Any] = {}
    for key, value in fields.items():
        if key.lower() in SENSITIVE_FIELDS:
            sanitized[key] = "[redacted]"
        else:
            sanitized[key] = value
    return sanitized


def log_event(logger: logging.Logger, event: str, **fields: Any) -> None:
    payload = {"event": event, **_sanitize_fields(fields)}
    logger.info(json.dumps(payload, ensure_ascii=True))
