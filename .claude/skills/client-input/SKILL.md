---
name: client-input
description: Write the client's answers, meeting notes or new requirements into platform-context.md (the product source) and close the matching open questions. Use when the user pastes or relays answers from the client, notes from a follow-up session, or a change in product intent.
---

# Record client input

`platform-context.md` is the single product source. Client answers go there first; the other specs are written from it.

1. Read what the user gives you, `platform-context.md` and `discovery/QUESTIONS.md`.
2. For each answer, find the question it closes (Q A1 ...). Quote the user's words for anything that changes scope, a pay or tax rule, or a policy; do not paraphrase those into something stronger or weaker.
3. Update `platform-context.md`:
   - Move the decision from "Open decisions" to "Decisions taken", with the source ("Client, 2026-12-10, answer to Q E8").
   - Update the module text, the principles or "Not part of this system" where the answer changes them.
   - When the answer raises a new question, add it to "Open decisions" and to `discovery/QUESTIONS.md` with a priority.
4. Mark the question answered in `discovery/QUESTIONS.md` (add an "Answer" line under its row's table, with the date). Do not delete questions.
5. If the specs already exist (phase 1 or later), list the sections of `business-requirements.md`, `architecture.md` and `tasks.md` the answer affects and change them with the `spec-change` skill.
6. Update `HANDOVER.md` ("Waiting on the user") and run `python3 tools/spec_check.py`.

Never invent an answer the client did not give. If the input is ambiguous, ask the user one precise question.
