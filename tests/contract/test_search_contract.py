import pytest
from pydantic import ValidationError

from mcp_searxng.models import ErrorResponse, SearchRequest, SearchResponse, SearchResult


def test_search_request_accepts_valid_payload():
    payload = {"query": "open source", "limit": 5}
    request = SearchRequest.model_validate(payload)
    assert request.query == "open source"
    assert request.limit == 5


def test_search_request_rejects_empty_query():
    with pytest.raises(ValidationError):
        SearchRequest.model_validate({"query": "   "})


def test_search_response_enforces_max_results():
    results = [SearchResult(title=f"t{i}", url=f"https://example.com/{i}") for i in range(20)]
    response = SearchResponse(results=results)
    assert len(response.results) == 20
    with pytest.raises(ValidationError):
        SearchResponse(results=results + [SearchResult(title="t20", url="https://example.com/20")])


def test_error_response_requires_code_and_message():
    error = ErrorResponse(code="validation_error", message="Invalid request")
    assert error.code == "validation_error"
