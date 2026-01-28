"""Shared models and error types for MCP SearxNG server."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    ValidationError,
    field_validator,
    model_validator,
)

QUERY_MAX_LENGTH = 512
DEFAULT_LIMIT = 20
MAX_LIMIT = 20

VALIDATION_ERROR_CODE = "validation_error"
CONFIG_ERROR_CODE = "config_error"
UPSTREAM_ERROR_CODE = "upstream_error"
UPSTREAM_TIMEOUT_CODE = "upstream_timeout"
INTERNAL_ERROR_CODE = "internal_error"


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class SearchRequest(StrictModel):
    query: str
    limit: int = Field(default=DEFAULT_LIMIT, ge=1, le=MAX_LIMIT)

    @field_validator("query")
    @classmethod
    def validate_query(cls, value: str) -> str:
        trimmed = value.strip()
        if not trimmed:
            raise ValueError("query must be non-empty")
        if len(trimmed) > QUERY_MAX_LENGTH:
            raise ValueError("query must be <= 512 characters")
        return trimmed


class SearchResult(StrictModel):
    title: str
    url: HttpUrl
    snippet: Optional[str] = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        trimmed = value.strip()
        if not trimmed:
            raise ValueError("title must be non-empty")
        return trimmed


class SearchResponse(StrictModel):
    results: list[SearchResult]
    provider: Optional[str] = None
    took_ms: Optional[int] = Field(default=None, ge=0)

    @model_validator(mode="after")
    def validate_result_count(self) -> "SearchResponse":
        if len(self.results) > MAX_LIMIT:
            raise ValueError("results must be <= 20")
        return self


class ErrorResponse(StrictModel):
    code: str
    message: str
    details: Optional[dict[str, Any]] = None
    retryable: Optional[bool] = None


class ProviderConfig(StrictModel):
    instance_url: HttpUrl


@dataclass
class MCPError(Exception):
    code: str
    message: str
    details: Optional[dict[str, Any]] = None
    retryable: Optional[bool] = None
    http_status: int = 500

    def to_response(self) -> ErrorResponse:
        return ErrorResponse(
            code=self.code,
            message=self.message,
            details=self.details,
            retryable=self.retryable,
        )


def error_from_validation(exc: ValidationError) -> MCPError:
    return MCPError(
        code=VALIDATION_ERROR_CODE,
        message="Invalid request",
        details={"errors": exc.errors()},
        retryable=False,
        http_status=400,
    )
