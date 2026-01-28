<!-- Sync Impact Report
- Version change: N/A → 1.0.0
- Modified principles: None (initial constitution)
- Added sections: None (filled template)
- Removed sections: None
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: None
-->
# MCP – Minimal Searxng Client Constitution

## Core Principles

### I. Model Context Protocol Fidelity
The server MUST implement the Model Context Protocol (MCP) semantics for
handshake, capabilities, tool invocation, and error handling exactly as
specified. Any protocol version pinning or deviations MUST be documented and
validated with compatibility tests. Rationale: MCP clients depend on strict
compatibility for interoperability.

### II. Deterministic JSON I/O and Schema Validation
All inbound requests and outbound responses MUST be JSON-serializable, schema
validated, and stable across releases. Errors MUST use a consistent, documented
shape and include a machine-readable code. Rationale: Deterministic schemas are
required for reliable client automation.

### III. Safe Tool Execution and Least Privilege
Only explicitly registered tools MAY be exposed. Tool inputs MUST be validated,
resource usage MUST be bounded (timeouts, size limits), and secrets MUST never
be returned in tool outputs. Default behavior is deny-by-default for any action
not explicitly allowed. Rationale: MCP servers broker execution on behalf of
clients and must minimize blast radius.

### IV. Observability Without Sensitive Leakage
Structured logging and tracing MUST capture request IDs, tool names, latency,
and error codes while excluding credentials, secrets, and user content unless
explicitly required for debugging and approved. Rationale: Operators need
actionable telemetry without violating privacy.

### V. Test and Release Discipline
Automated tests MUST cover MCP handshake, tool invocation, and error paths.
Integration tests MUST exist for any external dependency (e.g., searxng).
Breaking changes require a MAJOR version bump and explicit migration notes.
Rationale: Protocol servers are integration points; regressions are costly.

## Security and Privacy Requirements

- Secrets and instance URLs MUST be supplied via environment variables or secure
  secret stores; they MUST NOT be hard-coded.
- Outbound network calls MUST be restricted to approved hosts and protocols.
- Request sizes, response sizes, and execution times MUST be bounded with
  clear error responses on limit breaches.
- Logs and persisted artifacts MUST redact sensitive data; default retention is
  "no persistence" unless explicitly required.

## Development Workflow and Quality Gates

- Every change MUST include updated tests when protocol behavior, tool outputs,
  or error handling are affected.
- Code changes MUST be reviewed by another contributor or via documented
  self-review checklist in small repos.
- Documentation MUST be updated when capabilities, configuration, or defaults
  change.
- Releases MUST include version notes aligned to semantic versioning.

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

- This constitution supersedes conflicting project practices or templates.
- Amendments require a written proposal, rationale, and impact summary, reviewed
  in the same workflow as code changes.
- Versioning follows semantic versioning: MAJOR for breaking governance or
  protocol changes, MINOR for new principles or required sections, PATCH for
  clarifications and non-semantic edits.
- Every PR MUST include a constitution compliance check; exceptions require
  explicit, time-bounded approval documented in the PR.

**Version**: 1.0.0 | **Ratified**: 2026-01-29 | **Last Amended**: 2026-01-29
