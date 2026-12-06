# Tasks

The build list for phase 2. One row per feature id from `business-requirements.md`, plus setup rows (`S01`...) that create each code repository. Row order is the build order: it follows dependencies, not module numbers. Work the next unfinished row (see `implementation-status.md`).

State: **to write (phase 1).**

## What a row delivers

1. **Backend.** The feature's tables, its API operations and MCP tools from `architecture.md`, its events and jobs, seeds for its permissions and settings, and one test per rule named `F-Mxx-yy-Rn`. Every MCP tool has a test as an allowed role and as a refused role.
2. **Clients.** Each client in the Repositories column builds the feature's screens from its `<app>/architecture.md` and `design-system.md`, with tests for success, empty, loading, error and no-access states.
3. **Demo data.** The demo generator is extended with the feature's data (`test-data.md`).
4. **Checks.** CI passes, and `python tools/spec_check.py` passes here.
5. **Docs.** Any gap found while building is written into the docs first (`AGENTS.md`, Order of work).
6. **Status.** The row is recorded in `implementation-status.md` with its test command.

## Rows

| # | Id | Deliverable | Repositories | Tables | Channels | Tests | Branch |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Totals

To write.
