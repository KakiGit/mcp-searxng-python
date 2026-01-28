import httpx
import pytest

from mcp_searxng.models import ProviderConfig
from mcp_searxng.searxng_client import SearxngClient
from mcp_searxng.server import SearchServer


class TimeoutClient:
    async def get(self, url, params=None):
        request = httpx.Request("GET", url)
        raise httpx.ReadTimeout("timeout", request=request)


class UnreachableClient:
    async def get(self, url, params=None):
        request = httpx.Request("GET", url)
        raise httpx.RequestError("unreachable", request=request)


@pytest.mark.asyncio
async def test_upstream_timeout_returns_error():
    provider = ProviderConfig(instance_url="https://example.com")
    client = SearxngClient(provider, client=TimeoutClient())
    server = SearchServer(client, provider)

    response = await server.handle_search({"query": "open source"})
    assert response["code"] == "upstream_timeout"
    assert response["retryable"] is True


@pytest.mark.asyncio
async def test_upstream_unreachable_returns_error():
    provider = ProviderConfig(instance_url="https://example.com")
    client = SearxngClient(provider, client=UnreachableClient())
    server = SearchServer(client, provider)

    response = await server.handle_search({"query": "open source"})
    assert response["code"] == "upstream_error"
    assert response["retryable"] is True
