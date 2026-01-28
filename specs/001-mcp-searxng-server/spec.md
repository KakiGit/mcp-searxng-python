# Feature Specification: MCP SearxNG Search Server

**Feature Branch**: `001-mcp-searxng-server`  
**Created**: January 29, 2026  
**Status**: Draft  
**Input**: User description: "implement a Model Context Protocol (MCP) server in python that can use searxng to search in the Internet it can use env var SEARXNG_INSTANCE_URL to connect to a searxng instance"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Run a search via MCP (Priority: P1)

As a client developer, I can call a search tool through the MCP server to retrieve web search results for a query.

**Why this priority**: The primary value is enabling clients to perform internet searches through the MCP server.

**Independent Test**: Can be fully tested by starting the server, issuing a search request, and receiving results.

**Acceptance Scenarios**:

1. **Given** the server is running and a valid search query, **When** the client requests a search, **Then** the server returns a list of results with titles and URLs.
2. **Given** an empty or whitespace-only query, **When** the client requests a search, **Then** the server returns a validation error without contacting the search provider.

---

### User Story 2 - Configure the search endpoint (Priority: P2)

As an operator, I can configure the search provider endpoint so the server uses my chosen SearxNG instance.

**Why this priority**: The server must be able to target the correct SearxNG instance for results.

**Independent Test**: Can be fully tested by changing the configuration and verifying requests are sent to that endpoint.

**Acceptance Scenarios**:

1. **Given** the environment variable `SEARXNG_INSTANCE_URL` is set, **When** the server starts, **Then** it uses that value as the search endpoint.
2. **Given** `SEARXNG_INSTANCE_URL` is missing, **When** the server starts or receives a search request, **Then** it returns a clear configuration error.

---

### User Story 3 - Handle upstream failures safely (Priority: P3)

As a client developer, I receive a clear error response when the search provider is unavailable or returns an error.

**Why this priority**: Reliable error handling prevents client confusion and avoids server crashes.

**Independent Test**: Can be fully tested by pointing to an unavailable endpoint and verifying error responses.

**Acceptance Scenarios**:

1. **Given** the search provider is unreachable, **When** a search is requested, **Then** the server returns a structured error response and stays available for new requests.

---

### Edge Cases

- What happens when `SEARXNG_INSTANCE_URL` is missing or malformed?
- How does the system handle timeouts or non-2xx responses from the search provider?
- What happens when the query exceeds the maximum allowed length?
- How does the system handle an empty or malformed response from the search provider?
- How does the system respond to rate limiting by the search provider?

## Requirements *(mandatory)*

### Protocol & Safety Requirements *(mandatory for MCP server changes)*

- **PR-001**: System MUST maintain MCP protocol compatibility or explicitly document version pinning and client impact.
- **PR-002**: System MUST validate inbound MCP messages and reject invalid schemas with consistent error codes.
- **PR-003**: Exposed tools MUST be explicitly registered and guarded with timeouts and size limits.
- **PR-004**: System MUST avoid logging secrets or sensitive user content.

### Functional Requirements

- **FR-001**: System MUST expose a search tool to MCP clients that accepts a text query.
- **FR-002**: System MUST reject empty or whitespace-only queries with a clear validation error.
- **FR-003**: System MUST enforce a maximum query length of 512 characters and return a validation error when exceeded.
- **FR-004**: System MUST use the environment variable `SEARXNG_INSTANCE_URL` as the search endpoint configuration.
- **FR-005**: System MUST return results with, at minimum, a title and URL for each result.
- **FR-006**: System MUST return a structured error response when the search provider is unreachable or returns an error.
- **FR-007**: System MUST cap responses to a maximum of 20 results per request by default.

### Key Entities *(include if feature involves data)*

- **Search Request**: Represents a client search request, including query text and optional result limit.
- **Search Result**: Represents a single result item with title, URL, and optional snippet.
- **Search Provider Configuration**: Represents the configured search endpoint derived from `SEARXNG_INSTANCE_URL`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 95% of search requests return results within 3 seconds under normal network conditions.
- **SC-002**: 99% of invalid search requests return a clear validation error without server failure.
- **SC-003**: 90% of first-time users can complete a successful search within 2 minutes of server startup.
- **SC-004**: The system supports at least 50 concurrent search requests without increasing error rates above 1%.

## Assumptions

- The SearxNG instance is reachable from the server environment.
- The SearxNG instance does not require authentication for search requests in the initial scope.
- The server is used in trusted environments where the configuration can be set via environment variables.

## Dependencies

- Access to a running SearxNG instance.
- Ability to set the `SEARXNG_INSTANCE_URL` environment variable in the deployment environment.
