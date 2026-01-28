"""MCP server scaffolding and search tool handler."""

from __future__ import annotations

import asyncio
from typing import Any, Optional

from pydantic import ValidationError

from .logging import get_logger, log_event
from .models import (
    CONFIG_ERROR_CODE,
    DEFAULT_LIMIT,
    INTERNAL_ERROR_CODE,
    MCPError,
    ProviderConfig,
    SearchRequest,
    SearchResponse,
    error_from_validation,
)
from .searxng_client import SearxngClient


class SearchServer:
    def __init__(
        self,
        client: SearxngClient,
        provider: ProviderConfig,
        logger_name: str = "mcp_searxng",
    ) -> None:
        self.client = client
        self.provider = provider
        self.logger = get_logger(logger_name)

    async def handle_search(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Handle MCP tool invocation for search.

        Returns a dict to keep compatibility with MCP tool outputs.
        """
        try:
            request = SearchRequest.model_validate(payload)
        except ValidationError as exc:
            return error_from_validation(exc).to_response().model_dump()

        log_event(self.logger, "search.request", limit=request.limit)

        try:
            response = await self.client.search(request.query, request.limit)
            return response.model_dump()
        except MCPError as exc:
            log_event(self.logger, "search.error", code=exc.code)
            return exc.to_response().model_dump()
        except Exception:
            log_event(self.logger, "search.error", code=INTERNAL_ERROR_CODE)
            return MCPError(
                code=INTERNAL_ERROR_CODE,
                message="Internal error",
                retryable=False,
            ).to_response().model_dump()


def build_mcp_server(search_server: SearchServer):
    """Create and configure the MCP server using the official SDK.

    This is intentionally thin to keep MCP SDK usage centralized.
    """
    try:
        from mcp.server.fastmcp import FastMCP
    except Exception as exc:  # pragma: no cover - SDK import failure
        raise RuntimeError("MCP SDK is not available") from exc

    server = FastMCP("mcp-searxng", json_response=True)

    @server.tool(name="search_searxng", description="Search the web using SearxNG")
    async def search(query: str, limit: int = DEFAULT_LIMIT) -> dict[str, Any]:
        payload = {"query": query, "limit": limit}
        return await search_server.handle_search(payload)

    return server


def run_server(provider: ProviderConfig, client: Optional[SearxngClient] = None) -> None:
    if client is None:
        client = SearxngClient(provider)
    server = build_mcp_server(SearchServer(client, provider))
    run_async = getattr(server, "run_async", None)
    if callable(run_async):
        asyncio.run(run_async())
    else:
        server.run()


def main() -> None:
    from .config import load_provider_config

    provider = load_provider_config()
    run_server(provider)


if __name__ == "__main__":
    main()
