# SPEC — Restaurant Operations Platform (Aroma, Bay & Charles)

**Version:** 0.1 (draft, from the whiteboard discovery session)
**Status:** For review; many items depend on [QUESTIONS.md](QUESTIONS.md)
**Related:** [MEETING_SUMMARY.md](MEETING_SUMMARY.md)

> Conventions: **MUST / SHOULD / MAY** as in RFC 2119.
> **★** = starred on the whiteboard (emphasis, meaning to be confirmed, Q A2).
> `[Qxx]` = depends on an open question.

---

## 1. Overview

### 1.1 Problem
A franchise restaurant whose main service is lunch runs its daily operations across separate tools: 7shifts for scheduling, a POS for sales, and manual or separate tools for stock, payroll, purchasing, tax and HR. Staff schedules change often, labour cost is hard to optimise, and data is scattered.

### 1.2 Goal
One **AI-first** operations platform that covers:
- Order / Reservation
- Stock / Inventory
- Staff Management (Today Board, scheduling, attendance)
- Accounts (payroll, sales, purchase, tax)
- HR

Every capability is exposed through **MCP**, so AI agents can read data and take actions alongside humans.

### 1.3 Non-goals (v1, proposed)
- Replacing the POS (we integrate through its API)
- Full statutory payroll processing, unless confirmed `[Q F3]`
- Customer-facing ordering apps `[Q C1]`

---

## 2. Users & roles `[Q H2]`

| Role | Main needs |
|---|---|
| Owner / Franchisee | Labour %, P&L, approvals, AI-assisted insights |
| Manager | Build and adjust schedules, Today Board, purchasing, HR tasks |
| Captain (shift lead) | Run the shift, mark attendance, **submit the shift report** |
| Staff | View schedule, set availability, clock in/out, request swaps |
| Accountant / Lawyer | Tax and financial reports on request |
| Head office (franchisor) | Training records, compliance, roll-up reporting `[Q A4]` |
| AI agent (MCP client) | Every tool, limited by the role it acts for |

---

## 3. Architecture principles

1. **MCP / AI first.** Every module MUST publish its reads and writes as MCP tools and resources with typed schemas. The UI and the MCP server MUST share the same domain service layer, so the UI gets no capability the AI lacks.
2. **Human-in-the-loop.** Actions with financial or employment effect (publishing schedules, approving payroll, placing purchase orders, terminations) MUST pass through a configurable approval policy `[Q B3]`.
3. **Audit everything.** Every write, from a human or an AI, MUST be logged with actor, on-behalf-of user, timestamp, and before/after values.
4. **Integration over replacement** for the POS. 7shifts is replaced only after migration.
5. **Multi-location ready.** The data model SHOULD carry `location_id` and `franchise_id` from day one `[Q A3]`.
6. **Platform choice open:** custom build or extending ERPNext/Frappe HRMS `[Q A8]`.

```
 ┌──────────────┐   ┌──────────────┐   ┌────────────────┐
 │ Web/Mobile UI│   │ AI Agents    │   │ Today Board     │
 └──────┬───────┘   │ (MCP clients)│   │ (display)       │
        │           └──────┬───────┘   └───────┬────────┘
        ▼                  ▼                   ▼
   ┌─────────────────────────────────────────────────┐
   │  API layer (REST/GraphQL)  +  MCP server         │
   ├─────────────────────────────────────────────────┤
   │  Domain services: Orders · Inventory · Staff ·   │
   │  Payroll · Sales · Purchase · Tax · HR           │
   │  + Policy/approval engine + Audit log            │
   ├─────────────────────────────────────────────────┤
   │  Database                                        │
   └───────┬──────────────────────────┬──────────────┘
           ▼                          ▼
     POS API (sales)          7shifts API (migration)
```

---

## 4. Functional requirements

### 4.1 Order / Reservation (placeholder, to be detailed) `[Q C1–C3]`
- ORD-1: MUST record or ingest orders, at minimum by pulling them from the POS.
- ORD-2: SHOULD support table and group reservations.
- ORD-3: Order volume by time slot MUST be available to Staff Management for demand-based scheduling.

### 4.2 Stock / Inventory (placeholder, to be detailed) `[Q D1–D4]`
- INV-1: MUST maintain items, units, stock levels per location.
- INV-2: MUST receive stock from Purchase (§4.4.3).
- INV-3: SHOULD deduct stock from sales using recipes or BOMs `[Q D2]`.
- INV-4: SHOULD support periodic counts and variance reports.
- INV-5: SHOULD alert at reorder points.

### 4.3 Staff Management — Today Board

| ID | Requirement | Pri |
|---|---|---|
| STF-1 | **Today Board**: a live view of today's shifts showing who is scheduled, who has clocked in, late or absent staff, coverage per station, and current labour cost against target | MUST |
| STF-2 | **Scheduling**: create, edit and publish shifts (weekly view). Edits after publishing are frequent, so they MUST notify the affected staff and keep a version history | MUST |
| STF-3 | **Attendance**: record clock in/out (shared with Payroll, §4.4.1); flag late, no-show and early-out | MUST |
| STF-4 | **Types / Capability**: a staff profile holds roles and skills; a shift slot requires a capability | MUST |
| STF-5 | **Availability**: staff set recurring availability and time-off requests; the manager approves | MUST |
| STF-6 | **Station / Non-station**: shifts are either tied to a station (with minimum coverage per station per time slot) or non-station | MUST |
| STF-7 | **Cost optimisation ★**: show scheduled labour cost against forecast sales (labour %) and warn on overtime risk | SHOULD |
| STF-8 | **Auto-scheduling ★**: generate a draft schedule from availability, capability, station coverage, demand forecast, cost target and labour rules. A human reviews and publishes it | SHOULD |
| STF-9 | **7shifts migration ★**: one-off import of staff, roles, locations, availability, and historical schedules and punches `[Q E8]` | MUST |
| STF-10 | **7shifts data extraction ★**: repeatable export or sync for a parallel-run period `[Q E9]` | SHOULD |
| STF-11 | **Captain report**: an end-of-shift form for the Captain (attendance notes, incidents, sales notes, stock issues), submitted to the manager and stored `[Q E7]` | MUST |
| STF-12 | Shift swap and drop requests between staff, with manager approval | SHOULD |

### 4.4 Accounts

#### 4.4.1 Payroll
| ID | Requirement | Pri |
|---|---|---|
| PAY-1 | Calculate hours from **check-in/out** records, with manager edits and an audit trail | MUST |
| PAY-2 | Apply **rates from HR** (§4.5), effective-dated | MUST |
| PAY-3 | A configurable **rules engine** for overtime, statutory holiday pay, breaks and other premiums `[Q F5]` | MUST |
| PAY-4 | Produce a payroll summary per pay period, exportable to the payroll provider `[Q F3]` | MUST |
| PAY-5 | Track tips and tip pooling `[Q F5]` | MAY |

#### 4.4.2 Sales
| ID | Requirement | Pri |
|---|---|---|
| SAL-1 | Ingest sales from the **POS API** (items, totals, taxes, payments, time) on a schedule or in near real time `[Q F1]` | MUST |
| SAL-2 | Daily sales summary; sales by hour (feeds STF-7 and STF-8) | MUST |
| SAL-3 | Reconcile POS sales against deposits | SHOULD |

#### 4.4.3 Purchase
| ID | Requirement | Pri |
|---|---|---|
| PUR-1 | **Vendors**: vendor master, contacts, terms, price lists | MUST |
| PUR-2 | **Stock purchases**: purchase orders, receiving (updates inventory), vendor bills | MUST |
| PUR-3 | **Marketing ★**: record and categorise marketing spend, with optional campaign tagging `[Q F6]` | SHOULD |
| PUR-4 | **Asset management**: asset register, rent and other recurring expenses, depreciation schedules `[Q F7]` | SHOULD |

#### 4.4.4 Tax ★
| ID | Requirement | Pri |
|---|---|---|
| TAX-1 | Track sales tax collected (from the POS) and tax paid (on purchases) | MUST |
| TAX-2 | Produce tax reports **on request** for the lawyer or accountant ("Lawyer demand"), exportable as PDF and CSV `[Q F8]` | MUST |
| TAX-3 | Tax rules can be configured, with jurisdiction rules supplied by an advisor | SHOULD |

### 4.5 HR

| ID | Requirement | Pri |
|---|---|---|
| HR-1 | **Rates**: pay rates per employee and role, effective-dated; the only source of rates for Payroll | MUST |
| HR-2 | **Onboarding**: checklist workflow, document collection, contract, profile creation (which feeds Staff Management) | MUST |
| HR-3 | **Compliance / Documentation**: employee document store; certification expiry tracking with alerts `[Q G3]` | MUST |
| HR-4 | **Training**: training catalogue split into *Head office* and *In-house*; completion records. Completion MAY grant capabilities (STF-4) | SHOULD |
| HR-5 | **Termination**: offboarding checklist, final-pay trigger, access removal, records kept | SHOULD |
| HR-6 | **Hiring**: positions (headcount per role) and requisitions with an approval flow | SHOULD |

---

## 5. MCP interface (initial tool surface)

Tools follow the pattern `<module>.<verb>_<noun>`. Every write tool respects the approval policy (§3.2).

| Module | Read tools | Write tools |
|---|---|---|
| Staff | `staff.get_today_board`, `staff.list_shifts`, `staff.get_availability`, `staff.get_labour_cost` | `staff.create_shift`, `staff.update_shift`, `staff.generate_schedule`, `staff.publish_schedule`★approval, `staff.submit_captain_report` |
| Attendance | `attendance.list_punches`, `attendance.list_exceptions` | `attendance.clock_in`, `attendance.clock_out`, `attendance.adjust_punch` |
| Payroll | `payroll.preview_period`, `payroll.get_rules` | `payroll.approve_period`★approval |
| Sales | `sales.get_summary`, `sales.get_by_hour` | `sales.sync_from_pos` |
| Purchase | `purchase.list_vendors`, `purchase.list_pos`, `purchase.list_assets` | `purchase.create_po`★approval, `purchase.receive_po`, `purchase.record_expense` |
| Inventory | `inventory.get_levels`, `inventory.get_low_stock` | `inventory.record_count`, `inventory.adjust` |
| Tax | `tax.get_report` | — |
| HR | `hr.get_employee`, `hr.list_expiring_certs`, `hr.list_requisitions` | `hr.start_onboarding`, `hr.set_rate`★approval, `hr.record_training`, `hr.start_termination`★approval |

Example agent prompts the system should handle:
- "Who's on the grill today, and is anyone late?"
- "Draft next week's schedule and keep labour under 28% of forecast sales."
- "What did we spend on marketing last quarter?"
- "Prepare the HST report for the lawyer."
- "Whose food-handler certificates expire this month?"

---

## 6. Core data model (draft)

- **Location** (franchise_id, name, address, timezone)
- **Employee** (location_id, status, roles[], capabilities[], documents[])
- **Rate** (employee_id | role_id, amount, effective_from, effective_to)
- **Station** (location_id, name, min_coverage by time slot)
- **Availability** (employee_id, weekday/time ranges, time_off[])
- **Shift** (location_id, employee_id?, station_id?, start, end, status: draft/published, version)
- **Punch** (employee_id, shift_id?, in, out, source, edited_by)
- **CaptainReport** (shift/date, captain_id, fields…, submitted_at)
- **PayRule** (type: overtime/holiday/…, params)
- **PayPeriod** / **PayLine**
- **SaleRecord** (pos_ref, timestamp, items, tax, payments)
- **Item** / **StockLevel** / **StockMovement** / **Recipe** `[Q D2]`
- **Vendor** / **PurchaseOrder** / **Bill** / **Expense** (category incl. marketing)
- **Asset** (cost, acquired, depreciation method, schedule)
- **TaxEntry** / **TaxReport**
- **Training** (type: head_office/in_house) / **TrainingRecord**
- **Position** / **Requisition**
- **AuditLog** (actor, on_behalf_of, via: ui/mcp/api, action, diff)

---

## 7. Integrations

| System | Direction | Purpose | Status |
|---|---|---|---|
| POS (vendor TBD) | Inbound | Sales, items, taxes | `[Q F1]` |
| 7shifts | Inbound (one-off + optional sync) | Migration and data extraction | `[Q E8, E9]` |
| Payroll provider (TBD) | Outbound | Export pay summary | `[Q F3]` |
| Accounting system (TBD) | Outbound / sync | GL postings | `[Q F2]` |
| Head office | Outbound | Training and compliance roll-up | `[Q A4]` |

---

## 8. Non-functional requirements

- **Security:** role-based access control; MCP calls are authenticated and scoped to a user or role; PII is encrypted at rest.
- **Privacy:** PIPEDA compliance; Canadian data residency, if required `[Q H3]`.
- **Availability:** the Today Board and clock-in MUST be available during service hours. Offline clock-in is a candidate requirement `[Q H1]`.
- **Performance:** the Today Board refreshes within 5 s of a change.
- **Auditability:** full audit log (§3.3), with AI actions marked separately.
- **Localisation:** timezone per location; currency CAD `[Q A9]`.

---

## 9. Proposed phasing (to be confirmed, depends on Q A2/A7)

| Phase | Scope |
|---|---|
| **1** | Core data model and roles, HR (employees, rates, onboarding docs), 7shifts migration, Scheduling, Availability, Attendance, Today Board, Captain report, MCP server for these |
| **2** | Payroll (rules engine, export), POS sales ingestion, labour-cost view (cost optimisation) |
| **3** | Auto-scheduling, Purchase (vendors, POs, expenses, marketing), Stock/Inventory |
| **4** | Assets and depreciation, Tax reports, Training, Hiring and Termination, Order/Reservation |

Rationale: replacing 7shifts and the Today Board give the earliest standalone value, and later modules (payroll, cost optimisation) depend on their data.

---

## 10. Acceptance criteria (Phase 1, draft)

- [ ] All active staff, roles and availability are imported from 7shifts, and the imported counts match the 7shifts records.
- [ ] A manager can build, publish and edit a weekly schedule; affected staff are notified of changes.
- [ ] Staff can clock in and out; the Today Board shows live attendance and station coverage.
- [ ] A Captain can submit an end-of-shift report; the manager can view it.
- [ ] An MCP client can call `staff.get_today_board` and `staff.create_shift`, and every call is audit-logged.
