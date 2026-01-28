# MCP SearxNG Search Server

Python MCP server exposing a single `search` tool backed by a configurable SearxNG instance.

## Prerequisites
- Python 3.11
- A reachable SearxNG instance
- `SEARXNG_INSTANCE_URL` set to the instance base URL

## Install
```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```
The requirements install this package in editable mode so `python -m mcp_searxng.server` works.

## Run
```sh
export SEARXNG_INSTANCE_URL="https://your-searxng-instance"
python -m mcp_searxng.server
```

## Tool Input
```json
{
  "query": "open source metasearch",
  "limit": 5
}
```

## Tool Output
```json
{
  "results": [
    {"title": "SearxNG", "url": "https://searxng.org", "snippet": "..."}
  ],
  "provider": "searxng.org",
  "took_ms": 123
}
```

## Configuration
- `SEARXNG_INSTANCE_URL` (required): Base URL for the SearxNG instance.

## Notes
- Requests timeout after 3 seconds by default.
- Queries are validated (non-empty, max 512 chars) and results are capped at 20.
