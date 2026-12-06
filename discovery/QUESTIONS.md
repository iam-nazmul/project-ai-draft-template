# Open Questions — Aroma (Bay & Charles) Restaurant System

Questions raised by the whiteboard session (see [MEETING_SUMMARY.md](MEETING_SUMMARY.md)).
Priority: **P0** blocks the spec or architecture · **P1** needed before building that module · **P2** detail, can wait.

---

## A. Scope & business context

| # | P | Question |
|---|---|---|
| A1 | P0 | What does the boxed **"CD"** on the overview board mean? (A person's initials? A module? Continuous delivery?) |
| A2 | P0 | What do the **★ marks** mean: top priority, phase 2, or needs research? |
| A3 | P0 | Is this for **one location** (Bay & Charles) or **several franchise locations**? Does it need multi-location or multi-tenant support from day one? |
| A4 | P0 | Who is the customer: the **franchisee**, the **franchisor** (Aroma head office), or both? What must be reported to head office? |
| A5 | P1 | Is the product meant only for this client, or as a resellable SaaS for other restaurants? |
| A6 | P1 | Opening hours and services: lunch is primary. Do breakfast and snacks use the same menu, staff and flows, or different ones? |
| A7 | P1 | What is the MVP or first-release scope, and the target date? |
| A8 | P1 | Build on an existing platform (for example ERPNext/Frappe HRMS, which covers HR, payroll and accounting) or build custom? |
| A9 | P2 | Languages, currency (CAD?), and the jurisdiction for labour and tax law (Ontario?) |

## B. "MCP / AI first"

| # | P | Question |
|---|---|---|
| B1 | P0 | What does "AI first" mean in practice? (a) An AI agent can query and act on all data through MCP; (b) a chat or voice interface for managers; (c) AI-driven automation such as auto-scheduling and forecasting; or all three? |
| B2 | P0 | Which AI clients will connect (Claude, ChatGPT, an in-house agent)? Who uses them: owner, manager, captain, staff? |
| B3 | P1 | What may an AI agent do **without human approval**? (For example, publish a schedule, approve payroll, place a purchase order.) |
| B4 | P1 | Is a traditional web or mobile UI still needed, and for which roles? |

## C. Order / Reservation (not detailed on board)

| # | P | Question |
|---|---|---|
| C1 | P0 | What is in scope: dine-in orders, takeout, delivery platforms (Uber Eats, DoorDash), catering, table reservations? |
| C2 | P0 | Does ordering go through the existing POS, with this system only reading it, or does this system take orders? |
| C3 | P1 | Reservations: tables or group/catering bookings? Is there an existing tool (OpenTable, Resy)? |

## D. Stock / Inventory (not detailed on board)

| # | P | Question |
|---|---|---|
| D1 | P0 | How is stock tracked today? Is it counted by hand, and how often? |
| D2 | P1 | Are recipes or BOMs needed so that sales automatically deduct ingredients? |
| D3 | P1 | Does stock come from head office or a central commissary, or from independent vendors? |
| D4 | P2 | Track wastage and spoilage? Track expiry dates? |

## E. Staff Management / Today Board

| # | P | Question |
|---|---|---|
| E1 | P0 | What exactly does the **Today Board** show, and who looks at it (a wall screen, the manager's phone)? |
| E2 | P1 | "Scheduling updates frequently": how often and why (call-outs, shift swaps, demand)? Who may change a schedule? |
| E3 | P1 | List the staff **types and capabilities** and the **stations**. Which roles are non-station? |
| E4 | P1 | How do staff submit **availability** and request time off or swaps today (in the 7shifts app)? |
| E5 | P1 | **Cost optimisation**: what is the target, such as labour % of sales or a budget per shift? Is there sales history to forecast demand from? |
| E6 | P1 | **Auto-scheduling**: what are the hard constraints (minimum staff per station, maximum hours, breaks, minors) and the soft ones (preferences, fairness)? |
| E7 | P1 | **Captain**: who is the Captain? What does the Captain's report contain, and when is it submitted (per shift, per day)? Who receives it? |
| E8 | P0 | **7shifts**: which plan is the client on (API access)? Which data must be migrated (staff, roles, history, availability, time punches)? Is there a cut-over date? |
| E9 | P1 | Will 7shifts run **in parallel** for a while, or is this a hard switch? |

## F. Accounts

| # | P | Question |
|---|---|---|
| F1 | P0 | Which **POS** is in use, and is its API available to us? What data does it expose (sales, items, payments, tips)? |
| F2 | P0 | Is there an existing accounting system (QuickBooks, Xero, Sage)? Should we replace it or sync to it? |
| F3 | P1 | **Payroll**: is pay calculated here and exported to a provider (ADP, Wagepoint, Ceridian), or do we run payroll in full (deductions, T4s)? |
| F4 | P1 | **Check-in/out**: what is the clock-in method (POS, tablet, phone with GPS, biometric)? Does it replace 7shifts time clocking? |
| F5 | P1 | **Extra rules**: list them all (overtime threshold, statutory holiday pay, split shifts, call-in pay, tips and tip pooling). |
| F6 | P1 | **Purchase → Marketing ★**: what is tracked? Is it just spend, or campaigns and promotions as well? |
| F7 | P1 | **Asset management**: which assets (equipment, leasehold)? Which depreciation method? Is rent tracked as a recurring expense? |
| F8 | P0 | **TAX ★ / "Lawyer demand"**: does the lawyer or accountant define the tax rules, or do they need reports produced on request? Which taxes (HST, payroll remittances, corporate)? |
| F9 | P2 | Are franchise **royalties and fees** to head office part of Accounts? |

## G. HR

| # | P | Question |
|---|---|---|
| G1 | P1 | **Rates**: are rates set per person, per role, per station? Do they change over time and need to be versioned? |
| G2 | P1 | **Onboarding**: which steps and documents (ID, SIN, banking, contract, food-handler certificate)? Should signatures be digital? |
| G3 | P1 | **Compliance / documentation**: which certifications need expiry tracking (Food Handler, Smart Serve, WHMIS)? |
| G4 | P1 | **Training**: how do head-office and in-house training differ? Do completed trainings unlock capabilities (see E3)? |
| G5 | P2 | **Termination**: what does the workflow need (final pay, ROE, deactivating access)? |
| G6 | P2 | **Hiring**: who raises a requisition and who approves it? Is applicant tracking needed, or only requisitions and positions? |

## H. Non-functional

| # | P | Question |
|---|---|---|
| H1 | P1 | Which devices (manager desktop, staff phones, kitchen tablet)? Is offline operation required? |
| H2 | P1 | Roles and permissions: owner, manager, captain, staff, accountant, lawyer, head office? |
| H3 | P1 | Data privacy obligations (PIPEDA) and data residency (Canada)? |
| H4 | P2 | Hosting preference and budget? |
