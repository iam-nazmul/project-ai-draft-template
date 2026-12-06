---
name: spec-change
description: Change the platform's product or architecture docs the docs-first way - write the rule, keep every cross-reference consistent, run the spec checks, open and merge a docs pull request. Use for any new feature, rule, table, operation, MCP tool, event, permission or setting, or to fix a gap found while building.
---

# Change the specs

All product behaviour lives in this docs repository (`ai/` in the workspace). Code follows the docs, never the other way round.

1. Branch from `dev`: `chore-<short-title>`, or the feature branch name when the change belongs to a row.
2. Write the change where it belongs, in the same plain style as the surrounding text:
   - `platform-context.md` only when the user or the client changes product intent (use `client-input`).
   - `business-requirements.md`: the feature (`### F-Mxx-yy Title`, a `Channels:` line, rules `- R1.` ...) and the module's tables. A new decision goes in the decisions table as the next `D` number.
   - `architecture.md`: every operation, MCP tool (kind, permission, approval, input, output, feature), event, job, integration, permission (with seeded roles) and setting (type, default).
   - `tasks.md`: a new feature gets a row in dependency order; the totals line changes.
   - `<app>/architecture.md` for the screens that show it; `design-system.md` for a new component or pattern.
3. Every capability on a screen has an MCP tool, and every write tool names its permission and whether it needs approval. Keep that true in the same change.
4. Keep counts current in `implementation-status.md` and `README.md` where they are stated.
5. Run `python3 tools/spec_check.py`. Fix every error. Fix the warnings your change caused.
6. For a non-trivial change, run the `spec-reviewer` agent on the diff and fix what it finds.
7. Commit with `[F-Mxx-yy]: Title` or `[chore]: Title`, body lines starting with `- `, no co-author or generated-by lines. Push, open a pull request to `dev`, wait for the spec-check workflow, then merge with a merge commit (`ship-pr`).

Never drop an existing rule silently: when a rule changes meaning, say so in the pull request body.
