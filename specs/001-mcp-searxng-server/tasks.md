---

description: "Task list for MCP SearxNG Search Server"

---

# Tasks: MCP SearxNG Search Server

**Input**: Design documents from `/specs/001-mcp-searxng-server/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED for MCP protocol handling, tool invocation, and external integrations.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create package and test directory structure in src/mcp_searxng/__init__.py and tests/{unit,contract,integration}/
- [X] T002 Define runtime/test dependencies in requirements.txt
- [X] T003 [P] Add ruff/pytest configuration in pyproject.toml

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Implement structured logging helpers in src/mcp_searxng/logging.py
- [X] T005 Define shared error types and MCP error mapping helpers in src/mcp_searxng/models.py
- [X] T006 Create MCP server bootstrap and lifecycle scaffolding in src/mcp_searxng/server.py
- [X] T007 Wire CLI entrypoint to start the server in src/cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Run a search via MCP (Priority: P1) 🎯 MVP

**Goal**: MCP clients can invoke the search tool and receive validated results.

**Independent Test**: Start the server, call the search tool with a valid query, and receive structured results; invalid queries are rejected.

### Tests for User Story 1 (REQUIRED for MCP server changes) ⚠️

- [X] T008 [P] [US1] Contract test for search request/response schema in tests/contract/test_search_contract.py
- [X] T009 [P] [US1] Integration test for successful search tool invocation in tests/integration/test_search_tool.py
- [X] T010 [US1] Integration test for empty/whitespace query validation in tests/integration/test_search_tool.py

### Implementation for User Story 1

- [X] T011 [P] [US1] Implement SearchRequest/SearchResult/SearchResponse models in src/mcp_searxng/models.py
- [X] T012 [P] [US1] Implement SearxNG response parsing helpers in src/mcp_searxng/searxng_client.py
- [X] T013 [US1] Implement search tool handler with validation, limit cap, and timing in src/mcp_searxng/server.py
- [X] T014 [US1] Register search tool with MCP SDK in src/mcp_searxng/server.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Configure the search endpoint (Priority: P2)

**Goal**: Server uses the configured SearxNG instance and errors clearly when missing.

**Independent Test**: Set/unset SEARXNG_INSTANCE_URL and verify behavior during startup/tool invocation.

### Tests for User Story 2 (REQUIRED for MCP server changes) ⚠️

- [X] T015 [P] [US2] Integration test for SEARXNG_INSTANCE_URL usage in tests/integration/test_config.py
- [X] T016 [US2] Integration test for missing SEARXNG_INSTANCE_URL error in tests/integration/test_config.py

### Implementation for User Story 2

- [X] T017 [P] [US2] Implement ProviderConfig loading/validation from env in src/mcp_searxng/config.py
- [X] T018 [US2] Inject ProviderConfig into server/client initialization in src/mcp_searxng/server.py and src/mcp_searxng/searxng_client.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Handle upstream failures safely (Priority: P3)

**Goal**: Upstream errors/timeouts return structured errors without crashing the server.

**Independent Test**: Point to an unreachable instance and verify structured error responses.

### Tests for User Story 3 (REQUIRED for MCP server changes) ⚠️

- [X] T019 [P] [US3] Integration test for upstream timeout/unreachable handling in tests/integration/test_upstream_errors.py
- [X] T020 [P] [US3] Contract test for error response schemas in tests/contract/test_search_errors_contract.py

### Implementation for User Story 3

- [X] T021 [P] [US3] Implement httpx client with timeouts and error translation in src/mcp_searxng/searxng_client.py
- [X] T022 [US3] Map upstream failures to ErrorResponse with retryable flags in src/mcp_searxng/server.py
- [X] T023 [US3] Ensure logs exclude query content and secrets in src/mcp_searxng/server.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T024 [P] Add usage and configuration notes to README.md
- [X] T025 Run quickstart validation checklist in specs/001-mcp-searxng-server/quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Contract test for search request/response schema in tests/contract/test_search_contract.py"
Task: "Integration test for successful search tool invocation in tests/integration/test_search_tool.py"

# Launch model + client work in parallel:
Task: "Implement SearchRequest/SearchResult/SearchResponse models in src/mcp_searxng/models.py"
Task: "Implement SearxNG response parsing helpers in src/mcp_searxng/searxng_client.py"
```

---

## Parallel Example: User Story 2

```bash
# Launch config tasks in parallel:
Task: "Integration test for SEARXNG_INSTANCE_URL usage in tests/integration/test_config.py"
Task: "Implement ProviderConfig loading/validation from env in src/mcp_searxng/config.py"
```

---

## Parallel Example: User Story 3

```bash
# Launch upstream error tasks in parallel:
Task: "Integration test for upstream timeout/unreachable handling in tests/integration/test_upstream_errors.py"
Task: "Contract test for error response schemas in tests/contract/test_search_errors_contract.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently
