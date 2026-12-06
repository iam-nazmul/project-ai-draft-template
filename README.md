# Restaurant operations platform — docs

This repository is the source for the restaurant operations platform first built for Aroma (Bay & Charles), a franchise restaurant. It holds the product intent, the business requirements, and the architecture and delivery notes that agents use to build the applications. Application code lives in the application repositories, not here.

An agent working on any application reads these files first, and updates them here when the product changes. Documents in this repository do not refer to notes outside it, except the raw discovery material in `discovery/`, which `platform-context.md` is written from.

## Index

| Path | Purpose | State |
| --- | --- | --- |
| `platform-context.md` | Product source: who the platform serves, the modules, the principles, the decisions taken and the decisions still open. | Written (v0.1, from discovery) |
| `AGENTS.md` | Operating guide for any coding agent: what to read, phases, ownership, when to ask, git and pull-request rules. | Written |
| `CLAUDE.md` | Points Claude Code at `AGENTS.md`. | Written |
| `business-requirements.md` | Modules `M01`..., features `F-Mxx-yy`, numbered rules `R1`..., and the logical data model. | To write (phase 1) |
| `architecture.md` | Stack, API operations, MCP tools, events, scheduled jobs, integrations, permissions and settings. | To write (phase 1) |
| `tasks.md` | One deliverable per feature id in build order, with tables, channels, test ids and branch names. | To write (phase 1) |
| `implementation-status.md` | The current phase and the next unfinished item. Agents update it as each item passes. | Started |
| `backlog.md` | Work the user set aside for later. Not scope until written into the documents above. | Started |
| `test-data.md` | How demo and test data is made, and how test systems stay away from real staff and real money. | Started |
| `design-system.md` | Visual and interaction design for every client: principles, tokens, components, patterns, accessibility, quality gates. | To write (phase 1) |
| `deployment.md` | Where the applications run and how a merge into `dev` deploys. | To write (when a server exists) |
| `HANDOVER.md` | Shared memory between sessions and machines: where work stopped, what waits on the user, gotchas. Read first. | Current |
| `discovery/` | Raw inputs: whiteboard photos, meeting summary, open questions, first spec and BRD drafts. Read-only history; the documents above supersede them. | Input |
| `tools/` | `spec_check.py` (consistency checks, run in CI), `spec_split.py` (split and join the big specs), `setup-workspace` (set up the workspace on a new machine). | Written |
| `.claude/skills/`, `.claude/agents/` | Claude Code skills and review agents for this project, kept in git and copied to the workspace root by `tools/setup-workspace`. | Written |
| `workspace/` | Files that `tools/setup-workspace` writes to the workspace root (`AGENTS.md`, `launch.json`, `repos.txt`). | Written |
| `<app>/architecture.md` | Agent notes per code repository: stack, folders, conventions, the screens it owns. | To write once the applications are decided |

The code repositories sit beside this docs repository in one workspace folder, where this repository is checked out as `ai/`. Their names, and the GitHub owner that holds them, are open decisions (`platform-context.md`, Open decisions).
