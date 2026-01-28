import pytest
from pydantic import ValidationError

from mcp_searxng.models import ErrorResponse


def test_error_response_schema_requires_code_and_message():
    with pytest.raises(ValidationError):
        ErrorResponse(message="Missing code")

    with pytest.raises(ValidationError):
        ErrorResponse(code="error")


def test_error_response_allows_retryable_and_details():
    error = ErrorResponse(
        code="upstream_error",
        message="Upstream error",
        retryable=True,
        details={"status_code": 502},
    )
    assert error.retryable is True
    assert error.details["status_code"] == 502
