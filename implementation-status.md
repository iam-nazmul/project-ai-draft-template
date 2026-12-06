# Implementation status

## Current phase

Phase 0, setup. Started 2026-12-06. The docs repository structure, the agent guide, the skills, the review agents and the spec checks are in place. `platform-context.md` is written from the discovery session. Phase 1 (specs) starts once the P0 questions in `platform-context.md` (Open decisions) are answered, or the user says to start with assumptions.

## Next

| Item | State | Notes |
| --- | --- | --- |
| Docs repository structure and Claude tooling | Done | This repository: guide, skills, agents, `tools/spec_check.py`, workflow. |
| `platform-context.md` | Done (v0.1) | From the whiteboard session; to confirm with the client. |
| Local git | Done | `main`, `stage` and `dev` created 2026-12-06; work happens on `dev`. |
| GitHub remote | Waiting on the user | The GitHub owner and repository names. |
| P0 answers from the client | Waiting on the user | `discovery/QUESTIONS.md`, P0 rows. |
| Follow-up session on Order/Reservation and Stock/Inventory | Waiting on the user | Not detailed on the whiteboard. |
| Access to 7shifts and the POS API docs | Waiting on the user | Needed before phase 1 can write the integrations. |
| `business-requirements.md` | Next (phase 1) | |
| `architecture.md` | Phase 1 | Stack proposed by the agent, accepted by the user. |
| `tasks.md` | Phase 1 | |
| `test-data.md`, `design-system.md`, app notes | Phase 1 | |

## Built

| Feature | Test | Next |
| --- | --- | --- |
