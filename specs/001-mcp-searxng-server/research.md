# Phase 0 Research: MCP SearxNG Search Server

## Decision: Use MCP Python SDK for server implementation
- Rationale: Official SDK provides protocol-compliant handshake, tool registration, and error handling.
- Alternatives considered: Implement MCP JSON-RPC manually; rejected due to higher risk of protocol drift and validation gaps.

## Decision: Use httpx for outbound SearxNG requests (async) with hard timeouts
- Rationale: httpx supports async I/O, configurable timeouts, and structured exceptions for network errors.
- Alternatives considered: requests (sync, harder to integrate with async server); aiohttp (larger surface area, extra dependency).

## Decision: Use SearxNG JSON response via `/search` with `q` and `format=json`
- Rationale: SearxNG exposes a JSON format endpoint; using explicit `format=json` ensures machine-readable results.
- Alternatives considered: HTML parsing (fragile); other formats (RSS) which require more parsing and lose fields.

## Decision: Enforce result caps client-side (slice to 20) and validate limit input
- Rationale: Avoid reliance on provider-specific pagination or limit parameters; guarantees compliance with FR-007.
- Alternatives considered: Provider-side limit parameters; rejected due to possible variability across instances.

## Decision: Define tool input/output with pydantic models and JSON schema validation
- Rationale: Ensures deterministic schemas and aligns with constitution requirement for stable, validated I/O.
- Alternatives considered: Hand-rolled dict validation; rejected due to higher risk of inconsistent errors.
