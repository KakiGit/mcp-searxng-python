"""SearxNG client for performing search requests."""

from __future__ import annotations

import time
from typing import Any, Optional

import httpx

from .models import (
    MAX_LIMIT,
    UPSTREAM_ERROR_CODE,
    UPSTREAM_TIMEOUT_CODE,
    MCPError,
    ProviderConfig,
    SearchResponse,
    SearchResult,
)

DEFAULT_TIMEOUT_SECONDS = 3.0


class SearxngClient:
    def __init__(
        self,
        provider: ProviderConfig,
        *,
        timeout_seconds: float = DEFAULT_TIMEOUT_SECONDS,
        client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        self.provider = provider
        self.timeout_seconds = timeout_seconds
        self._client = client

    def _build_url(self) -> str:
        base = str(self.provider.instance_url).rstrip("/")
        return f"{base}/search"

    async def search(self, query: str, limit: int) -> SearchResponse:
        params = {
            "q": query,
            "format": "json",
        }
        capped_limit = min(limit, MAX_LIMIT)
        url = self._build_url()
        started = time.perf_counter()

        client = self._client or httpx.AsyncClient(timeout=self.timeout_seconds)
        try:
            try:
                response = await client.get(url, params=params)
            except httpx.TimeoutException as exc:
                raise MCPError(
                    code=UPSTREAM_TIMEOUT_CODE,
                    message="Upstream timeout",
                    retryable=True,
                    http_status=504,
                ) from exc
            except httpx.RequestError as exc:
                raise MCPError(
                    code=UPSTREAM_ERROR_CODE,
                    message="Upstream request failed",
                    retryable=True,
                    http_status=502,
                ) from exc
        finally:
            if self._client is None and hasattr(client, "aclose"):
                await client.aclose()

        if response.status_code >= 400:
            raise MCPError(
                code=UPSTREAM_ERROR_CODE,
                message="Upstream error",
                details={"status_code": response.status_code},
                retryable=response.status_code >= 500,
                http_status=502,
            )

        payload = response.json()
        results = []
        for item in payload.get("results", [])[:capped_limit]:
            title = item.get("title") or ""
            url = item.get("url") or ""
            snippet = item.get("content") or item.get("snippet")
            if not title or not url:
                continue
            try:
                results.append(SearchResult(title=title, url=url, snippet=snippet))
            except Exception:
                continue

        took_ms = int((time.perf_counter() - started) * 1000)
        provider_label = getattr(self.provider.instance_url, "host", str(self.provider.instance_url))
        return SearchResponse(results=results, provider=str(provider_label), took_ms=took_ms)
