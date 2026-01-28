# Data Model: MCP SearxNG Search Server

## Entity: SearchRequest
- Fields:
  - query: string (required)
  - limit: integer (optional, default 20, max 20)
- Validation:
  - query must be non-empty after trim
  - query length <= 512 characters
  - limit must be between 1 and 20 if provided

## Entity: SearchResult
- Fields:
  - title: string (required)
  - url: string (required, absolute URL)
  - snippet: string (optional)
- Validation:
  - title must be non-empty
  - url must be a valid URL

## Entity: SearchResponse
- Fields:
  - results: list[SearchResult] (required)
  - provider: string (optional, e.g. instance hostname)
  - took_ms: integer (optional)
- Validation:
  - results length <= 20

## Entity: ErrorResponse
- Fields:
  - code: string (machine-readable)
  - message: string (human-readable)
  - details: object (optional)
  - retryable: boolean (optional)
- Validation:
  - code must be stable across releases

## Entity: ProviderConfig
- Fields:
  - instance_url: string (required, from SEARXNG_INSTANCE_URL)
- Validation:
  - instance_url must be a valid absolute URL
