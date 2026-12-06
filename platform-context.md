# Platform context

Product intent for the restaurant operations platform. This file is the product source. Requirements and architecture are written from it, in this same repository.

It was written on 2026-12-06 from the discovery session with the client (8 whiteboard photos, `discovery/`). No transcript exists, so some readings are interpretations. Open points are listed at the end of this file and in `discovery/QUESTIONS.md`; when the client answers one, the answer is written here (skill `client-input`).

## Goal

The platform runs the daily operation of a franchise restaurant: orders and reservations, stock, staff and the shift of the day, money (payroll, sales, purchases, tax) and people (HR). Today these live in separate tools: 7shifts for scheduling, a POS for sales, and manual or separate tools for the rest. Staff schedules change often, labour cost is hard to control, and the data is scattered.

The first customer is **Aroma, Bay & Charles**, a franchise location. Lunch is the main service; breakfast and snacks are secondary.

The platform is **MCP / AI first**: every capability a person has on a screen, an AI agent has through MCP tools, through the same service layer, under the same permissions. AI is not an add-on to the screens.

## Who it serves

| Actor | What they do |
| --- | --- |
| Owner / franchisee | Watches labour %, sales and costs; approves money and employment actions; asks the AI for insight |
| Manager | Builds and adjusts schedules, runs the Today Board, purchasing, HR tasks |
| Captain (shift lead) | Runs the shift, marks attendance, submits the end-of-shift report |
| Staff | See their schedule, set availability, clock in and out, request swaps |
| Accountant / lawyer | Receives tax and financial reports on request |
| Head office (franchisor) | Training, compliance and roll-up reporting (scope open, Q A4) |
| AI agent | Calls MCP tools on behalf of one of the people above, with that person's permissions |

## Modules

From the whiteboard overview, plus HR, which had its own board. Each becomes a module id (`M01`, `M02` ...) with feature ids in `business-requirements.md`. Order/Reservation and Stock/Inventory were named but not broken down; they need a follow-up session.

### Order / Reservation
Orders (at minimum read from the POS), reservations. Order volume by time of day feeds staff planning. Scope open (Q C1 to C3).

### Stock / Inventory
Items, units, stock levels per location, receiving from purchases, counts and variances, reorder alerts, possibly recipes that deduct ingredients from sales (Q D1 to D4).

### Staff management — the Today Board
- **Today Board**: a live view of the day: who is scheduled, who has arrived, who is late or absent, coverage per station, labour cost so far.
- **Scheduling**: schedules change often; changes reach the staff affected.
- **Attendance**: who actually came, and when.
- **Types and capabilities**: roles and skills decide who can work which station.
- **Availability**: when each person can work; time off.
- **Station and non-station** shifts.
- **Cost optimisation** ★ and **auto-scheduling** ★: draft schedules from availability, capability, coverage, demand and a cost target; a person publishes.
- **7shifts** ★: migrate off it, and extract its data (including during any parallel run).
- **Report submission by the Captain** at the end of the shift.

### Accounts (MCP / AI first)
- **Payroll**: hours from check-in/out; rates owned by HR; extra rules (overtime, holiday pay and others).
- **Sales**: from the existing POS through its API.
- **Purchase**: stock purchases, vendors, marketing spend ★, asset management (rent, depreciation).
- **Tax** ★: driven by "lawyer demand": reports for, or rules from, the client's lawyer or accountant.

### HR
Rates; onboarding; compliance and documentation; training (head-office and in-house); termination; hiring (requisitions and positions).

★ = starred on the whiteboard. Its meaning (priority, phase 2, or needs research) is open (Q A2).

## Principles

These come from the client's own words on the board or follow directly from them.

1. **MCP / AI first.** Every module publishes its reads and writes as MCP tools with typed inputs and outputs. Screens and MCP tools call the same service layer, so a screen never has a capability that the AI lacks, and the AI never has one a person with the same role lacks.
2. **A person approves consequences.** Actions with financial or employment effect (publishing a schedule, approving payroll, placing a purchase order, changing a rate, terminating) go through an approval policy the owner controls. What an AI may do alone is configuration (Q B3).
3. **Everything is audited.** Every write records the actor, on whose behalf, through which channel (screen, MCP, API, integration), when, and what changed. AI actions are marked.
4. **Integrate, don't replace, the POS.** Sales come in through the POS API. The platform does not change POS data.
5. **Replace 7shifts only after migration is verified.** Imported counts reconcile with 7shifts before cut-over.
6. **Rules are data.** Pay rules, rates, station coverage, approval limits and tax rules are configuration, not code.
7. **Ready for more locations.** Location and franchise are part of the data from day one, even if one location goes live first (Q A3).
8. **Staff data is personal data.** Collect only what a module needs, show it only to the roles that need it, keep test systems away from real people (`test-data.md`).

## Done, for each module

- The spec and the code describe the same behaviour.
- The success path and the failure paths in the spec have tests, one test per rule (`F-Mxx-yy-Rn`).
- Every write that moves money, changes pay or a rate, publishes a schedule, or hires or terminates someone is approved per policy and audited.
- Every screen action has an MCP tool, and every MCP tool is covered by a test that runs it as a role allowed and as a role refused.
- A rule, rate or threshold that is configurable is not hardcoded.
- The API and MCP contracts change in the same change as the code.

## How it will be delivered

This file is the single product source. Documents written from it stay in this repository.

People set the product and accept the architecture. Agents implement accepted specs (`AGENTS.md`). They do not invent product scope or a technology the decisions below do not name. A missing spec is a writing task, not a reason to start coding that module.

## Decisions taken

| Choice | Decision | Source |
| --- | --- | --- |
| AI access | MCP first: every capability exposed as MCP tools over the shared service layer | Whiteboard ("MCP / AI first") |
| POS | Integrate through its API; do not replace | Whiteboard (Sales → POS API) |
| Scheduling tool | Replace 7shifts, after migrating its data | Whiteboard (7shifts → migration, data extraction) |
| Pay rates | Owned by HR, used by Payroll | Whiteboard (Payroll → Rates (HR)) |
| Shift report | Submitted by the Captain | Whiteboard |
| Training | Two kinds: head office and in-house | Whiteboard |

## Open decisions

The build cannot start (phase 2) until the P0 items are answered. Full list with priorities: `discovery/QUESTIONS.md`.

| Topic | Open question | Ref |
| --- | --- | --- |
| Meaning of ★ and "CD" | What the stars mean; what the boxed "CD" is | Q A1, A2 |
| Customer and tenancy | One location or many; franchisee, franchisor or both; product for other restaurants or not | Q A3, A4, A5 |
| AI | What "AI first" means in practice; which AI clients; what an AI may do without approval | Q B1 to B3 |
| Order / Reservation | Scope; whether orders stay in the POS | Q C1, C2 |
| Stock | How stock is tracked today | Q D1 |
| Today Board | What it shows and where it is shown | Q E1 |
| 7shifts | Plan and API access, which data, cut-over date, parallel run | Q E8, E9 |
| POS and accounting | Which POS and its API; existing accounting system | Q F1, F2 |
| Tax | What "lawyer demand" means | Q F8 |
| Payroll | Calculate and export, or run payroll in full | Q F3 |
| Applications | Which clients exist (manager web app, staff phone app, Today Board display, MCP server only?) | Q B4, H1 |
| Stack | Language, framework, database, hosting, data residency | Q A8, H3, H4 (decided in phase 1, accepted by the user) |
| Repositories | Names of the code repositories and the GitHub owner that holds them | — (user) |
| Jurisdiction | Province, currency, labour and tax law, languages | Q A9 (assumed Ontario, CAD, English until answered) |

## Not part of this system (proposed, to confirm)

- A replacement POS.
- Customer-facing ordering apps (Q C1).
- Full statutory payroll processing, unless Q F3 says otherwise.
