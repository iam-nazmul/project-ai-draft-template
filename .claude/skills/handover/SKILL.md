---
name: handover
description: Update HANDOVER.md and implementation-status.md at the end of a piece of work so any later session, on any machine or in the cloud, can continue. Use after every row, at the end of a batch, before stopping, and when the user asks where things stand.
---

# Keep the handover current

`HANDOVER.md` is in git, so it travels with the docs repository. Keep it short and true.

1. Rewrite "Where we stopped (date, phase)" first: what merged (repository and pull request numbers), the open batch (its rows, its branches in each repository, the rows already committed), what is deployed where, what was checked and how, and the exact next step.
2. Update "Waiting on the user" (only user steps: accounts, API access, secrets, client answers, product choices) and "Gotchas" (things that cost time; remove ones that no longer apply).
3. Update `implementation-status.md`: the phase, the "Next" table, the "Built" table (bare feature id in the first cell, test command, next id).
4. Never write secrets, tokens, real phone numbers, real staff details or passwords into either file.
5. During a batch, commit on the docs branch `batch-rows-<first>-<last>-handover` after every row and push it. At the end of the batch, or before stopping mid-batch, open its pull request (`[chore]: Update handover`) and merge it into `dev`. Before git exists, just save the files.
