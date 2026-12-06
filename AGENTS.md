# Agent operating guide

This file is the operating guide for any coding agent on the restaurant operations platform. Product behaviour stays in the documents named below. Do not add a feature, table, column, event, route or MCP tool they do not name, and do not drop one.

## What to read

1. `HANDOVER.md`: what the last session did, local state, gotchas. Read it first in every session.
2. `implementation-status.md`: the current phase and the next item.
3. `tasks.md`, once it exists.
4. `platform-context.md`: the product source.
5. `business-requirements.md`
6. `architecture.md`
7. `<app>/architecture.md` for the application being built.
8. `design-system.md` before building any screen.

`backlog.md` lists work the user set aside; it is not scope until its rules are written into the documents above. `test-data.md` says how test data is made and how test systems stay away from real people. `discovery/` holds the raw client inputs; read it only to check where something in `platform-context.md` came from.

## Phases

The work runs in phases. `implementation-status.md` names the current one.

1. **Phase 0, setup.** This docs repository, git, the GitHub remote once the user names the owner, the workspace folder, and answers to the P0 questions in `platform-context.md` (Open decisions).
2. **Phase 1, specs.** Write, from `platform-context.md`:
   - `business-requirements.md`: modules `M01` onward, feature ids `F-Mxx-yy`, numbered rules `R1`, `R2` ... per feature, a `Channels:` line per feature, and the logical data model per module (tables, columns, keys, checks).
   - `architecture.md`: the stack (proposed by the agent, accepted by the user), every API operation, every MCP tool, every event, every scheduled job, every integration (POS, 7shifts, payroll, accounting), the permission catalogue and the settings catalogue.
   - `tasks.md`: one row per feature id in build order, plus setup rows `S01`... that create each code repository.
   - `test-data.md`, `design-system.md`, and one `<app>/architecture.md` per application.
   Resolve a gap by choosing the configurable design and writing it down as a decision. A gap that changes what is built is asked (Ownership).
3. **Phase 2, build.** Implement `tasks.md` row by row: backend and MCP tools first for each feature, then the clients that use it.
4. **Phase 3, run.** Deploy to a test server, walk every flow signed in as each role and through an MCP client, fix what is found, and keep `deployment.md` current.

## Ownership

You own implementation. After the user says to start, do not wait for review, approval or a continue command.

- Implement the next unfinished row in `tasks.md`. Row order is the order.
- Run that feature's tests. When they pass, record the feature id, the test command and the next id in `implementation-status.md`.
- Continue until the last row is done. A later session resumes from `implementation-status.md` and `HANDOVER.md`.
- A helper agent may research, fix a failing test or build a separate app. You still integrate the result and run the tests.
- When a version is missing, look up the current stable version. Do not invent one.
- Fix small bugs and UX gaps on your own judgment, and write the rule into the docs in the same change.
- Ask the user only when: the documents contradict each other and reading them does not resolve it; a required secret, account or API access (POS, 7shifts, payroll provider) is missing; a security or privacy concern appears; or a decision changes what is built (a product choice, a policy, a pay or tax rule). Stop that piece until they answer and keep working on the rest.
- A security concern is: a secret in a repository, an authentication bypass, a plaintext password, a read or write across locations or franchises that the rules do not allow, an MCP tool that does more than the caller's role allows, an approval-required action that can run without approval, or a response, log or tool output that carries pay details, bank details, SIN or other identity numbers beyond what the rule allows.

## Order of work for a change

Docs first, then backend and MCP, then clients.

1. Write the rule in this repository (requirements, architecture, the app's notes). Open a pull request to `dev`, merge it.
2. Implement it in the backend with tests, including the MCP tool and its permission test. Regenerate the API and MCP contracts. Open a pull request to `dev`, merge it when the full test suite passes.
3. Implement the screens in each client with tests. Open a pull request to `dev` per app, merge it.
4. Once `deployment.md` names a server, deploy and check it running; before that, run the local stack and the checks. Update `HANDOVER.md`.

## Batches

Rows are built in batches to spend less time on pull requests. A batch is consecutive rows of `tasks.md`, at most 8, ending before the next setup row (`S..`) or at a natural break between modules.

- Each repository the batch touches gets one branch and one pull request for the whole batch: `batch-rows-<first>-<last>-<short-title>` (docs gap fixes `...-docs`, status and handover `...-handover`).
- Inside a branch, each row is its own commit (`[F-Mxx-yy]: Title`), pushed when the row is done, so a later session can continue from the remote branch.
- Each row still gets its own tests, the repository's full check, and an `access-auditor` run on that row's changes (in the background), with the findings fixed before the pull request.
- Merge order: docs gap fixes, then backend, then the clients, then the handover. `HANDOVER.md` and `implementation-status.md` are updated on the handover branch after every row and pushed.
- A batch pull request title is `[batch]: Rows <first> to <last>, <short title>`, with one body bullet per row.

## Build choices

None are locked yet. Phase 1 proposes the stack, the applications and the repository names in `architecture.md`; the user accepts them, and they are then listed here as locked. Until then, these hold because the client asked for them (`platform-context.md`):

- Every capability is an MCP tool on the same service layer as the screens.
- Approval-required actions go through one approval policy; every write is audited with actor, on-behalf-of and channel.
- Location and franchise are carried on owned data from day one.
- Money is integer minor units. Status columns are text plus a check.
- A test id is `{feature-id}-R{n}`.

## Git and pull requests

GitHub account: `iam-nazmul`. The GitHub owner for the repositories is an open decision; ask before creating remotes.

Branch line: `main`, then `stage` from `main`, then `dev` from `stage`. Create every branch from `dev`. A branch name is lowercase words separated by hyphens with the feature id and a short title, for example `f-m03-01-today-board`. A batch uses `batch-rows-<first>-<last>-<short-title>`. A setup branch uses `chore-...` or `tooling-...`.

Open a pull request for every branch, targeting `dev`. Merge it into `dev` yourself, with a merge commit, when the change is sound and its checks pass; do not ask. Leave `dev` into `stage` and `stage` into `main` for the user.

Commit message:

```
[F-M03-01]: Short title

- What changed and why
- Another point
```

The subject is the feature id in square brackets, a colon and a title (`[chore]:` or `[tooling]:` for setup; a batch pull request title starts `[batch]:`). Every body line is a bullet starting with `- `. Do not add a `Co-authored-by` trailer, and do not add any "Generated with" line to commits, pull requests or documents. Do not force-push, skip hooks or change git configuration.

## Working habits

- Keep `HANDOVER.md` current at the end of every piece of work: what merged, what is deployed, what was checked and how, what is left, and gotchas. Keep "Where we stopped" first.
- Put repeated local steps in `tools/` as small scripts with a `tools/README.md` entry, so they are versioned and CI can run them.
- Test credentials are only for local or clearly named test systems, come from the project's `.env` or seed files, and are never pasted into chat or committed.
- Never use real staff data, real pay data or real POS data in a test system. Imports from 7shifts or the POS in a test system use generated or anonymised data (`test-data.md`).
- Never send real messages from a test system: outbound SMS, email and push are captured, not sent.
- When the client answers an open question, write it into `platform-context.md` with the `client-input` skill before building on it.

## Claude tooling

Skills, agents and checks for this project live in git, not on one computer:

- `.claude/skills/` holds the project skills: `client-input`, `spec-change`, `spec-check`, `next-row`, `handover`, `ui-check`, `ship-pr`. `.claude/agents/` holds the review agents: `spec-reviewer`, `access-auditor`, `ux-reviewer`. They are plain project files: no plugin, no marketplace.
- A session started in this repository has them directly. `tools/setup-workspace` copies them to the workspace root's `.claude/`, so a session started there has them too. Change a skill here, never in the root copy, and run `tools/setup-workspace` again to refresh the copy.
- `tools/spec_check.py` checks the specs; the `spec-check` workflow runs it on every pull request.
- Auto memory on one computer is not shared. Anything a later session needs goes into `HANDOVER.md`, the specs or the skills.
