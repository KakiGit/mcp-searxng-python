# Quickstart: MCP SearxNG Search Server

## Prerequisites
- Python 3.11
- A reachable SearxNG instance
- Environment variable `SEARXNG_INSTANCE_URL` set to the instance base URL

## Install
```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

## Run
```sh
export SEARXNG_INSTANCE_URL="https://your-searxng-instance"
python -m mcp_searxng.server
```

## Example MCP Tool Call (conceptual)
```json
{
  "tool": "search",
  "arguments": {
    "query": "open source metasearch",
    "limit": 5
  }
}
```

## Expected Result Shape
```json
{
  "results": [
    {"title": "SearxNG", "url": "https://searxng.org", "snippet": "..."}
  ]
}
```

## Troubleshooting
- If `SEARXNG_INSTANCE_URL` is missing, the server returns a configuration error.
- If the instance is unreachable, the server returns a structured upstream error.
