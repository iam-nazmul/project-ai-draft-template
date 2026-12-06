---
name: next-row
description: Build the next batch of unfinished tasks.md rows end to end (docs gap fixes, backend and MCP tools with a test per rule, clients, checks, one pull request per repository per batch merged to dev, status and handover). Use when asked to continue the build, work the next row, or "keep going".
---

# Build the next batch of rows

Only in phase 2 (`implementation-status.md`). In phase 0 or 1, say so and work on the specs instead.

The docs repository is checked out as `ai/` beside the code repositories named in `ai/workspace/repos.txt`. If it is not, stop and run `ai/tools/setup-workspace` first.

Rows are built in batches (`ai/AGENTS.md`, Batches): consecutive rows of `ai/tasks.md`, at most 8, ending before the next setup row (`S..`) or a natural break between modules. One branch and one pull request per repository per batch, one commit per row.

1. **Find the batch.** Read `ai/HANDOVER.md` ("Where we stopped"), then `ai/implementation-status.md`. The next row is the first row of `ai/tasks.md` not listed under "Built". If "Where we stopped" names an open batch, continue it; else choose the batch from the next row. Read `ai/AGENTS.md` once per session.
2. **Read the spec for the batch.** For each row: the feature and its module's tables in `ai/business-requirements.md`; its operations, MCP tools, events, jobs, permissions and settings in `ai/architecture.md` (grep the feature id); the app notes for each repository in the batch; `ai/design-system.md` for any screen.
3. **Gaps first, once per batch.** Fix every gap of the batch's rows on one docs branch `batch-rows-<first>-<last>-docs` with the `spec-change` skill; run the `spec-reviewer` in the background and merge the docs pull request before the backend one. Ask the user only for a product, pay, tax or policy choice, a missing secret or account, or a security concern; keep working on other rows meanwhile.
4. **Backend, row by row.** Branch `batch-rows-<first>-<last>-<short-title>` from `dev`. For each row: the migration, the service functions, the API operations, the MCP tools (sharing the same service functions), events, jobs, seeds; one test per rule named `F-Mxx-yy-Rn`; for each MCP tool a test as an allowed role and as a refused role, and for an approval tool a test that it does not act without approval. Start the `access-auditor` in the background on the row's changes, run the full check, commit the row (`[F-Mxx-yy]: Title`) and push. Fix the auditor's findings in the next commit before the pull request.
5. **Clients.** For each client in the batch: one branch per batch, one commit per row; build the screens from the app notes and the design system, add tests, run the app's checks and the `ui-check` skill.
6. **Record after each row.** Add the row to "Built" in `ai/implementation-status.md` and update "Where we stopped" in `ai/HANDOVER.md` on the docs branch `batch-rows-<first>-<last>-handover`, and push it; do not merge yet.
7. **Ship at the end of the batch.** Use the `ship-pr` skill per repository in the order docs, backend, clients, then merge the handover pull request last.
8. Continue with the next batch unless the user asked to stop.

Never: invent scope the docs do not name, add a technology `architecture.md` does not name, skip a failing test, let an MCP tool bypass the permission or approval checks, or use real staff, pay or POS data in a test system.
