import pytest

from mcp_searxng.models import ProviderConfig, SearchResponse, SearchResult
from mcp_searxng.server import SearchServer


class FakeClient:
    def __init__(self) -> None:
        self.last_query = None
        self.last_limit = None

    async def search(self, query: str, limit: int) -> SearchResponse:
        self.last_query = query
        self.last_limit = limit
        results = [SearchResult(title="Example", url="https://example.com")]
        return SearchResponse(results=results, provider="example", took_ms=5)


@pytest.mark.asyncio
async def test_search_tool_success():
    provider = ProviderConfig(instance_url="https://example.com")
    client = FakeClient()
    server = SearchServer(client, provider)
    response = await server.handle_search({"query": "open source", "limit": 1})

    assert response["results"][0]["title"] == "Example"
    assert client.last_query == "open source"
    assert client.last_limit == 1


@pytest.mark.asyncio
async def test_search_tool_rejects_empty_query():
    provider = ProviderConfig(instance_url="https://example.com")
    client = FakeClient()
    server = SearchServer(client, provider)

    response = await server.handle_search({"query": "   "})
    assert response["code"] == "validation_error"
