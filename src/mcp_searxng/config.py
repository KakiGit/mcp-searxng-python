"""Configuration loader for the SearxNG provider."""

from __future__ import annotations

import os

from pydantic import ValidationError

from .models import CONFIG_ERROR_CODE, MCPError, ProviderConfig


def load_provider_config() -> ProviderConfig:
    value = os.getenv("SEARXNG_INSTANCE_URL")
    if not value:
        raise MCPError(
            code=CONFIG_ERROR_CODE,
            message="SEARXNG_INSTANCE_URL is required",
            retryable=False,
            http_status=500,
        )

    try:
        return ProviderConfig(instance_url=value)
    except ValidationError as exc:
        raise MCPError(
            code=CONFIG_ERROR_CODE,
            message="Invalid SEARXNG_INSTANCE_URL",
            details={"errors": exc.errors()},
            retryable=False,
            http_status=500,
        ) from exc
