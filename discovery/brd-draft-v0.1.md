# Business Requirements Document (BRD)
## Restaurant Operations Platform — Aroma (Bay & Charles)

| | |
|---|---|
| **Version** | 0.1 (draft) |
| **Date** | 2026-12-06 |
| **Status** | For client review. Not baselined. |
| **Sources** | Whiteboard discovery session (8 photos), [MEETING_SUMMARY.md](MEETING_SUMMARY.md) |
| **Related** | [SPEC.md](SPEC.md) (functional/technical spec) · [QUESTIONS.md](QUESTIONS.md) (open questions) |

> This BRD states **what the business needs and why**. The *how* (system behaviour, MCP tools, data model) is in [SPEC.md](SPEC.md).
> `[Qxx]` marks a requirement that depends on an open question. **★** marks items starred on the whiteboard (meaning to be confirmed, `[Q A2]`).

---

## 1. Executive summary

Aroma (Bay & Charles) is a franchise restaurant whose main service is lunch, with breakfast and snacks as a secondary service. Today it runs on separate tools: **7shifts** for staff scheduling, a **POS** for sales, and manual or disconnected methods for stock, payroll, purchasing, tax and HR.

The business wants **one operations platform** covering ordering, inventory, staff, accounts and HR, built **"MCP / AI first"**: owners, managers and AI agents can query and act on the business through the same interface. The biggest expected value is in **staff scheduling**: replacing 7shifts, generating schedules automatically, and keeping labour cost under control.

---

## 2. Business background and problem statement

### 2.1 Current state
| Area | How it works today |
|---|---|
| Scheduling & attendance | 7shifts. Schedules change frequently. |
| Sales | Existing POS (vendor not yet identified) `[Q F1]` |
| Payroll | Based on check-in/out times, HR-owned rates and extra rules. Tooling unknown `[Q F3]` |
| Purchasing, vendors, assets | Not systematised (assumed) |
| Stock / Inventory | Unknown `[Q D1]` |
| Tax | Handled with, or on request of, the client's lawyer/accountant `[Q F8]` |
| HR (onboarding, compliance, training, hiring, termination) | Not systematised (assumed). Some training comes from head office. |

### 2.2 Problems to solve
1. **Data is scattered** across tools, so nobody has one view of the day, the week or the business.
2. **Schedules change often** and are built by hand, which takes manager time and causes gaps in coverage.
3. **Labour cost is hard to control**: there is no live link between the schedule, actual attendance and sales.
4. **Back-office work is manual**: payroll preparation, purchasing, tax reporting and HR paperwork.
5. **AI cannot help** today, because the data and actions aren't exposed in a way an agent can use.

---

## 3. Business objectives

| ID | Objective | How success is measured (targets to be set with the client) |
|---|---|---|
| OBJ-1 | Give managers a single live view of each day's operation | Today Board in daily use by managers and Captains |
| OBJ-2 | Cut the time managers spend building and fixing schedules | Hours per week spent scheduling, before vs after |
| OBJ-3 | Keep labour cost within a target share of sales ★ | Labour cost % of sales vs target `[Q E5]` |
| OBJ-4 | Retire 7shifts without losing historical data ★ | 7shifts subscription ended; migrated records reconcile with source |
| OBJ-5 | Make payroll accurate and quick to prepare | Payroll corrections per period; time to close a pay period |
| OBJ-6 | Produce tax and financial reports on demand ★ | Time to deliver a report requested by the lawyer/accountant |
| OBJ-7 | Keep staff compliant and trained | Zero lapsed mandatory certifications; training completion rate |
| OBJ-8 | Let AI agents safely do day-to-day operational work | Share of routine queries/actions handled through AI, with full audit trail |

---

## 4. Stakeholders

| Stakeholder | Interest |
|---|---|
| Owner / Franchisee | Profitability, labour %, approvals, insight |
| Store manager | Scheduling, daily operations, purchasing, HR admin |
| Captain (shift lead) | Running the shift, attendance, end-of-shift report |
| Staff | Their schedule, availability, clock-in/out, swaps, pay |
| Accountant / Lawyer | Tax and financial reports on request |
| Head office (franchisor) | Training, compliance, roll-up reporting `[Q A4]` |
| Project sponsor / "CD" | Unknown, the boxed "CD" on the board needs identifying `[Q A1]` |

---

## 5. Scope

### 5.1 In scope
1. **Order / Reservation**: at minimum, order data from the POS; reservations to be defined `[Q C1–C3]`
2. **Stock / Inventory**: items, stock levels, receiving, counts `[Q D1–D4]`
3. **Staff Management**: Today Board, scheduling, attendance, availability, capabilities, stations, auto-scheduling ★, cost optimisation ★, 7shifts migration and data extraction ★, Captain report
4. **Accounts**: Payroll, Sales (via POS API), Purchase (stock, vendors, marketing ★, assets), Tax ★
5. **HR**: rates, onboarding, compliance/documentation, training (head office and in-house), termination, hiring (requisitions, positions)
6. **AI / MCP access** to all of the above

### 5.2 Out of scope (proposed, to be confirmed)
- Replacing the POS. The platform reads from it.
- Full statutory payroll processing (deductions, remittances, year-end slips), unless confirmed `[Q F3]`
- Customer-facing ordering or reservation apps `[Q C1]`
- Replacing an existing accounting system, unless confirmed `[Q F2]`

---

## 6. Business requirements

Priority: **Must** = needed for the business to adopt the platform · **Should** = important, can follow · **Could** = nice to have.
The *Spec ref* column traces each requirement to [SPEC.md](SPEC.md).

### 6.1 Cross-cutting

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-01 | Everything a person can see or do in the platform, an authorised AI agent can also see or do, through MCP ("AI first"). | Must | §3.1, §5 |
| BR-02 | Actions with money or employment consequences (publishing schedules, approving payroll, purchase orders, rate changes, terminations) need human approval, under a policy the owner controls `[Q B3]`. | Must | §3.2 |
| BR-03 | Every change, by a person or an AI, is recorded: who, on whose behalf, when, and what changed. | Must | §3.3 |
| BR-04 | Each user only sees and does what their role allows (owner, manager, Captain, staff, accountant, head office) `[Q H2]`. | Must | §2, §8 |
| BR-05 | The platform supports more franchise locations later without rework `[Q A3]`. | Should | §3.5 |
| BR-06 | Employee personal data is protected in line with Canadian privacy law (PIPEDA) `[Q H3]`. | Must | §8 |

### 6.2 Staff Management

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-10 | Managers and Captains see a **Today Board**: who is scheduled, who has arrived, who is late or absent, coverage per station, and labour cost so far. | Must | STF-1 |
| BR-11 | Managers can build, publish and change schedules. Staff are told when their shifts change. | Must | STF-2 |
| BR-12 | The business records actual attendance (check-in/out) and sees lateness and no-shows. | Must | STF-3 |
| BR-13 | Each staff member has defined roles and capabilities, so only qualified people are scheduled at each station. | Must | STF-4 |
| BR-14 | Staff record their availability and time-off requests; managers approve them. | Must | STF-5 |
| BR-15 | The business distinguishes station shifts (with minimum coverage) from non-station shifts. | Must | STF-6 |
| BR-16 | ★ Managers see scheduled labour cost against expected sales, and are warned about overtime before it happens. | Should | STF-7 |
| BR-17 | ★ The platform drafts a schedule automatically from availability, capabilities, coverage needs, expected demand and cost target. A manager reviews and publishes it. | Should | STF-8 |
| BR-18 | ★ All useful 7shifts data (staff, roles, availability, historical schedules and punches) moves to the new platform before 7shifts is retired `[Q E8]`. | Must | STF-9 |
| BR-19 | ★ The business can keep pulling data from 7shifts during any parallel-run period `[Q E9]`. | Should | STF-10 |
| BR-20 | The Captain submits a report at the end of each shift; the manager can review it `[Q E7]`. | Must | STF-11 |
| BR-21 | Staff can request shift swaps or drops, subject to manager approval. | Should | STF-12 |

### 6.3 Accounts — Payroll

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-30 | Hours worked come from check-in/out records, with manager corrections recorded. | Must | PAY-1 |
| BR-31 | Pay uses the rates set by HR, with the correct rate for each date. | Must | PAY-2 |
| BR-32 | Overtime, holiday pay and other extra rules are applied automatically and can be configured `[Q F5]`. | Must | PAY-3 |
| BR-33 | A pay-period summary can be produced and handed to the payroll provider `[Q F3]`. | Must | PAY-4 |
| BR-34 | Tips and tip pooling are tracked `[Q F5]`. | Could | PAY-5 |

### 6.4 Accounts — Sales

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-40 | Sales come in from the existing POS automatically, with no re-keying `[Q F1]`. | Must | SAL-1 |
| BR-41 | The business sees daily sales and sales by hour, which also drive labour planning. | Must | SAL-2 |
| BR-42 | POS sales can be reconciled against bank deposits. | Should | SAL-3 |

### 6.5 Accounts — Purchase

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-50 | The business keeps a list of vendors with contacts, terms and prices. | Must | PUR-1 |
| BR-51 | Stock is ordered from vendors and received into inventory; vendor bills are recorded. | Must | PUR-2 |
| BR-52 | ★ Marketing spend is recorded and categorised, optionally by campaign `[Q F6]`. | Should | PUR-3 |
| BR-53 | Assets, rent and other recurring costs are tracked, including depreciation `[Q F7]`. | Should | PUR-4 |

### 6.6 Accounts — Tax ★

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-60 | Sales tax collected and tax paid on purchases are tracked. | Must | TAX-1 |
| BR-61 | Tax reports are produced on request for the lawyer/accountant, as PDF and CSV `[Q F8]`. | Must | TAX-2 |
| BR-62 | Tax rules can be set or updated as advised by the lawyer/accountant. | Should | TAX-3 |

### 6.7 Stock / Inventory (to be detailed in a follow-up session)

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-70 | The business knows its stock levels by item at each location. | Must | INV-1 |
| BR-71 | Received purchases update stock. | Must | INV-2 |
| BR-72 | Sales reduce ingredient stock automatically using recipes `[Q D2]`. | Should | INV-3 |
| BR-73 | Periodic counts and variance reports are supported. | Should | INV-4 |
| BR-74 | The business is alerted when an item falls below its reorder point. | Should | INV-5 |

### 6.8 Order / Reservation (to be detailed in a follow-up session)

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-80 | Order data (at minimum from the POS) is available in the platform `[Q C2]`. | Must | ORD-1 |
| BR-81 | Reservations (tables and/or groups) are supported `[Q C3]`. | Should | ORD-2 |
| BR-82 | Order volume by time of day feeds staff planning. | Must | ORD-3 |

### 6.9 HR

| ID | Requirement | Priority | Spec ref |
|---|---|---|---|
| BR-90 | HR is the single owner of pay rates; rates are dated so history is kept `[Q G1]`. | Must | HR-1 |
| BR-91 | New hires go through a standard onboarding checklist with document collection; completing it creates their staff profile `[Q G2]`. | Must | HR-2 |
| BR-92 | Employee documents are stored, and expiring certifications trigger alerts `[Q G3]`. | Must | HR-3 |
| BR-93 | Head-office and in-house training is recorded; completed training can qualify staff for stations `[Q G4]`. | Should | HR-4 |
| BR-94 | Terminations follow a standard checklist: final pay, access removal, records kept `[Q G5]`. | Should | HR-5 |
| BR-95 | Positions and hiring requisitions are tracked, with approval `[Q G6]`. | Should | HR-6 |

---

## 7. Business rules (known so far)

| ID | Rule |
|---|---|
| RULE-1 | Pay rates come only from HR. Payroll never holds its own rates. |
| RULE-2 | Payable hours are based on check-in/out, not on the schedule. |
| RULE-3 | A staff member may only be scheduled at a station they are qualified for. |
| RULE-4 | Auto-generated schedules are drafts until a person publishes them. |
| RULE-5 | The Captain submits the shift report. |
| RULE-6 | Sales figures come from the POS; the platform does not change POS data. |
| RULE-7 | Tax outputs follow the rules and requests of the client's lawyer/accountant. |
| RULE-8 | Training is either *Head office* or *In-house*. |

Rules still to be gathered: overtime and holiday thresholds, break rules, minimum staffing per station, approval limits for purchases, rate-change approval `[Q E6, F5, B3]`.

---

## 8. Assumptions

1. The client is in Ontario, Canada; currency is CAD and Ontario labour/tax law applies `[Q A9]`.
2. The POS has an API we are allowed to use `[Q F1]`.
3. The client's 7shifts plan lets us export or access their data through the API `[Q E8]`.
4. One location (Bay & Charles) at launch, with more franchise locations possible later `[Q A3]`.
5. A payroll provider runs the actual pay; the platform prepares the figures `[Q F3]`.
6. Staff have smartphones for schedules and clock-in `[Q H1]`.

## 9. Constraints

- The POS stays in place; the platform must integrate with it.
- 7shifts can only be retired after migration is verified.
- Franchise obligations to head office (training, reporting, possibly royalties) must be respected `[Q A4, F9]`.
- Employee data must meet PIPEDA; Canadian data residency may be required `[Q H3]`.

## 10. Dependencies

| Dependency | Needed for | Status |
|---|---|---|
| POS vendor identified and API access | Sales, Tax, cost optimisation, auto-scheduling | Open `[Q F1]` |
| 7shifts account and API/export access | Migration (BR-18) | Open `[Q E8]` |
| Payroll provider and export format | BR-33 | Open `[Q F3]` |
| Accounting system (if any) | Accounts integration | Open `[Q F2]` |
| Lawyer/accountant input on tax rules | Tax | Open `[Q F8]` |
| Follow-up session on Orders and Inventory | §6.7, §6.8 | Not scheduled |

## 11. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| POS API is unavailable or limited | No automated sales data, so cost optimisation and tax weaken | Confirm POS and API early; fall back to scheduled export files |
| 7shifts data can't be fully extracted | History lost; staff re-enter data | Check plan and API access before committing; run in parallel |
| Scope is broad (5 modules) | Delays to first value | Phase delivery; staff scheduling first (see §12) |
| AI agents take wrong actions | Financial or staff harm | Approval policy (BR-02) and full audit trail (BR-03) |
| Unclear meaning of ★ and "CD" | Wrong priorities | Resolve `[Q A1, A2]` before baselining |
| Labour/tax rules misconfigured | Pay errors, compliance exposure | Rules signed off by client's accountant/lawyer |

---

## 12. Proposed release plan (to be confirmed)

| Phase | Business outcome | Requirements |
|---|---|---|
| **1** | Leave 7shifts; run each day from the Today Board | BR-01–06, BR-10–15, BR-18–20, BR-90–92 |
| **2** | Accurate payroll and live labour cost against sales | BR-16, BR-30–33, BR-40–41 |
| **3** | Automated scheduling, purchasing and stock control | BR-17, BR-21, BR-50–52, BR-70–74 |
| **4** | Full back office: assets, tax, training, hiring/termination, orders/reservations | BR-34, BR-42, BR-53, BR-60–62, BR-80–82, BR-93–95 |

---

## 13. Decisions needed before baselining

These P0 questions from [QUESTIONS.md](QUESTIONS.md) block sign-off of this BRD:

- **A1** What "CD" means · **A2** What ★ means · **A3** One location or many · **A4** Franchisee, franchisor, or both
- **B1/B2** What "AI first" means in practice, and which AI clients and users
- **C1/C2** Order/Reservation scope, and whether orders stay in the POS
- **D1** How stock is tracked today
- **E1** What the Today Board shows and where · **E8** 7shifts plan, data and cut-over
- **F1** Which POS · **F2** Existing accounting system · **F8** What "Lawyer demand" means for tax

---

## 14. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Owner / Franchisee | | | |
| Project sponsor | | | |
| Business analyst | | | |
