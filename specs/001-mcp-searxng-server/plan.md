# Implementation Plan: MCP SearxNG Search Server

**Branch**: `001-mcp-searxng-server` | **Date**: 2026-01-29 | **Spec**: `/workspaces/mcp-searxng-python/specs/001-mcp-searxng-server/spec.md`
**Input**: Feature specification from `/specs/001-mcp-searxng-server/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement a Python MCP server that exposes a single search tool backed by a configurable SearxNG instance, validates queries, enforces limits/timeouts, and returns structured results/errors while maintaining MCP protocol fidelity.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: MCP Python SDK, httpx, pydantic
**Storage**: N/A (stateless, in-memory only)
**Testing**: pytest
**Target Platform**: Linux server (container or VM)
**Project Type**: single
**Performance Goals**: 95% of searches return within 3 seconds under normal network conditions
**Constraints**: query length <= 512, default result cap 20, outbound request timeout <= 3s, no secrets in logs
**Scale/Scope**: 50 concurrent search requests; single-tool MCP server

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- MCP protocol fidelity is preserved or explicitly versioned.
- All request/response schemas and error shapes are documented and validated.
- Tool exposure is deny-by-default with timeouts and resource limits.
- Observability captures IDs/latency without sensitive data leakage.
- Tests cover handshake, tool invocation, and external dependency integration.

## Project Structure

### Documentation (this feature)

```text
specs/001-mcp-searxng-server/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
src/
├── mcp_searxng/
│   ├── __init__.py
│   ├── config.py
│   ├── models.py
│   ├── server.py
│   └── searxng_client.py
└── cli.py

tests/
├── contract/
├── integration/
└── unit/
```

**Structure Decision**: Single-project Python package with an MCP server entrypoint plus a SearxNG client module; tests split into unit, contract, and integration suites.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | N/A |

## Constitution Check (Post-Design)

- MCP protocol fidelity is preserved or explicitly versioned.
- All request/response schemas and error shapes are documented and validated.
- Tool exposure is deny-by-default with timeouts and resource limits.
- Observability captures IDs/latency without sensitive data leakage.
- Tests cover handshake, tool invocation, and external dependency integration.
