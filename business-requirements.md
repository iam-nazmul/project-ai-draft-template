# Business requirements

The modules, features, rules and logical data model of the restaurant operations platform, written from `platform-context.md`.

State: **to write (phase 1).** The outline below is the shape every section follows. The first draft of business requirements from discovery is in `discovery/brd-draft-v0.1.md` and `discovery/SPEC.md`; use them as input, not as the format.

## How to read this document

- **Modules** are `M01`, `M02` ... Each module owns its data; the backend module folder uses the module's short name, given in its heading.
- **Features** are `F-Mxx-yy`. A feature is one deliverable in `tasks.md`.
- **Rules** are numbered `R1`, `R2` ... inside each feature. The test for a rule has the id `F-Mxx-yy-Rn`. A rule says what the system must do. A rule that names a setting uses that setting's default unless the owner changes it.
- **Channels** say where a feature is used. The codes are fixed when the applications are decided; `MCP` (an MCP tool) and `SYS` (a worker, consumer, scheduled job or integration) exist from the start.
- **Permissions** are named `module.action`. The permission an operation or MCP tool needs is listed in `architecture.md`.

## Actors

To write from `platform-context.md` (Who it serves), with the scope of each: one location, a franchise, or head office.

## Decisions taken for gaps in the context

| # | Gap | Decision |
| --- | --- | --- |

## Data conventions

To write in phase 1: ids, timestamps, `location_id` and `franchise_id` on owned rows, money in minor units, status columns as text plus a check, audit columns, archiving.

## Feature format

Each module is a `## Mxx Title (short name)` section with one `### F-Mxx-yy Title` per feature and a `### Mxx tables` table at the end:

```
### F-Mxx-yy Title

One paragraph saying what the feature is for.

Channels: <codes>

- R1. What the system must do, testable.
- R2. ...
```

Proposed modules, from `platform-context.md` (to confirm in phase 1): platform and access, HR, staff management (scheduling, attendance, Today Board), payroll, sales, purchase, stock and inventory, order and reservation, tax, AI and MCP, reports.
