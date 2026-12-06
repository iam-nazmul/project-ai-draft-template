# Handover

Read this first in every session, then `AGENTS.md`. Keep "Where we stopped" first and current.

## Start prompt for the next session

> Work in this docs repository (or the workspace folder that holds it as `ai/`). Sync with `HANDOVER.md` and continue. Follow `AGENTS.md`.

## Where we stopped (2026-12-06, phase 0)

- The docs repository structure is set up in `Desktop/analysis`: `README.md`, `AGENTS.md`, `CLAUDE.md`, `platform-context.md` (v0.1, from the whiteboard), skeletons of `business-requirements.md`, `architecture.md`, `tasks.md`, `test-data.md`, `design-system.md`, plus `implementation-status.md`, `backlog.md`, the skills in `.claude/skills/`, the review agents in `.claude/agents/`, `tools/` and the `spec-check` workflow.
- The discovery inputs (whiteboard photos, meeting summary, questions, first spec, first BRD draft) are in `discovery/`.
- `python3 tools/spec_check.py` passes on the skeletons.
- Local git repository with `main`, `stage` and `dev` (all at the first commit); work happens on `dev`. No remote yet.
- Next: answers to the P0 questions, then phase 1 starting with `business-requirements.md`.

## Next

1. The user answers the P0 questions in `discovery/QUESTIONS.md`; write each answer into `platform-context.md` with the `client-input` skill.
2. Phase 1: write `business-requirements.md`, then `architecture.md` (propose the stack for the user to accept), then `tasks.md`, `test-data.md`, `design-system.md` and the app notes.
3. Merging `dev` into `stage` and `stage` into `main` stays with the user.

## Waiting on the user

- The GitHub owner (user or organization) and names for the docs and code repositories, so the remote can be created.
- Answers to the P0 questions (`platform-context.md`, Open decisions).
- A follow-up session with the client on Order/Reservation and Stock/Inventory.
- Access to 7shifts (plan with API or export) and the POS API documentation.

## Gotchas

- The whiteboard readings in `discovery/MEETING_SUMMARY.md` include interpretations; check one against the photo in `discovery/whiteboard/` before building on it.
