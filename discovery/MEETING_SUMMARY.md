# Meeting Summary — Restaurant Management System Discovery

**Source:** 8 whiteboard photos (`whiteboard/2778.jpg`, `whiteboard/2789.jpg`–`whiteboard/2795.jpg`) from a requirements discovery session.
**Date of capture:** 2026-12-05 (file date)
**Client / context:** Aroma (Bay & Charles), a franchise restaurant

> This summary is reconstructed from the whiteboards alone; no transcript or verbal notes were available.
> Items marked *interpretation* are my best reading and should be checked. Open points are in [QUESTIONS.md](QUESTIONS.md).

---

## 1. Business context

| Item | Captured on board |
|---|---|
| Client | **Aroma (Bay & Charles)**, labelled *(franchises)*, so a franchise location and possibly several |
| Business type | Restaurant |
| Primary service | **Lunch** |
| Secondary service | Breakfast / snacks *(secondary)* |
| Guiding principle | **"MCP / AI first"**: the system should be usable by AI agents through MCP, not only through a UI |
| Unexplained note | A boxed **"CD"** beside the module list (meaning unknown) |

## 2. Modules identified

The overview board (`2778.jpg`) lists four modules:

1. **Order / Reservation**
2. **Stock / Inventory**
3. **Staff Management**
4. **Accounts**

A fifth area, **HR**, got its own board (`2795.jpg`). Order/Reservation and Stock/Inventory were **not detailed** in any photo.

---

## 3. Staff Management — "Today Board" (`2789.jpg`, `2790.jpg`)

The module centres on a **"Today Board"**, a live daily view of who is working, where, and when.

| Topic | Notes | Flag |
|---|---|---|
| Scheduling | Schedules **update frequently** | |
| Attendance | Tracks who actually showed up | |
| Types / Capability | Staff roles and skills, for example who can work which station | |
| Availability | When each staff member can work | |
| Station / Non-station | Two kinds of staff: assigned to a station (line, grill, cash) or not (floater, manager, cleaning) *(interpretation)* | |
| Cost optimisation | Keep labour cost down when scheduling | ★ |
| Auto-scheduling | Build schedules automatically from availability, capability and demand | ★ |
| 7shifts Scheduler | The client uses **7shifts** today | |
| — Migration | Move off 7shifts | ★ |
| — Data extraction | Pull existing data out of 7shifts | ★ |
| Report submission by Captain | The shift lead ("Captain") submits a report, likely end of shift or day | |

## 4. Accounts (`2791.jpg` → `2794.jpg`)

Labelled **(MCP / AI first)**.

### 4.1 Payroll
- **Check in / out**: clock times drive pay
- **Rates (HR)**: pay rates are owned by HR
- **Extra rules**: overtime, holiday pay, etc.

### 4.2 Sales
- **POS API**: sales data comes in from the existing POS through its API

### 4.3 Purchase
- **Stock**: ingredient and supply purchases, linked to inventory
- **Vendor**: supplier management
- **Marketing ★**: marketing spend
- **Asset management**: rent, depreciation, etc.

### 4.4 TAX ★
- **Lawyer demand**: tax handling depends on the client's lawyer or accountant, either to define the rules or to receive reports *(interpretation)*

## 5. HR (`2795.jpg`)

- **Rates**: the source of pay rates used by Payroll
- **Onboarding**
- **Compliance / Documentation**
- **Training**
  - Head office training (franchisor-run)
  - In-house training (run at the store)
- **Termination**
- **Hiring**
  - Requisition
  - Position

---

## 6. Key takeaways

1. **Scope:** an end-to-end operating system for a franchise restaurant covering front of house, back of house, people and money.
2. **Staff scheduling is the most detailed area.** Replacing 7shifts, with auto-scheduling and cost optimisation, looks like the main value.
3. **Integrate rather than replace** the POS: sales come in through the POS API.
4. **MCP / AI first** is an architecture requirement. Every module should expose its data and actions as MCP tools.
5. **Starred items (★)** mark emphasis: Cost optimisation, Auto-scheduling, 7shifts migration, Data extraction, Marketing, TAX. It is not confirmed whether ★ means priority, phase 2, or "needs research" (see QUESTIONS.md).
6. **Gaps:** Order/Reservation and Stock/Inventory were named but not broken down. They need a follow-up session.

## 7. Next steps (proposed)

- [ ] Confirm the readings and interpretations in this summary with the client
- [ ] Get answers to [QUESTIONS.md](QUESTIONS.md), especially the blocking questions
- [ ] Hold a follow-up session on Order/Reservation and Stock/Inventory
- [ ] Get access to the 7shifts account and POS API docs, and identify which POS is in use
- [ ] Review and baseline [SPEC.md](SPEC.md) v0.1
