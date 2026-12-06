# Test data

How demo and test data is made, and how test systems stay away from real staff, real pay and real money.

State: **started.** The rules below hold now; the dataset and the test people are written in phase 1, once the modules are known.

## Rules

- A non-production system holds only generated or anonymised data. No real names, phone numbers, emails, addresses, SIN, bank details or pay of real staff.
- A 7shifts or POS import in a test system runs against a sandbox account, or against an export whose people have been replaced with generated ones. The import tool refuses a real account in a test environment.
- Outbound SMS, email and push in a test system are captured and shown in an outbox screen, never sent.
- A test system never calls a real payroll provider, accounting system or bank; it calls fakes with the same contract.
- Test credentials come from the project's `.env` or seed files and are never committed or pasted into chat.
- MCP clients used for testing connect only to a test system, with a test user.

## Demo dataset

To write in phase 1: one franchise with two locations, stations, roles and capabilities, about 30 staff with availability, eight weeks of shifts and punches, POS sales by hour shaped like a lunch-first restaurant, vendors, purchase orders, stock items, and HR records with some certifications close to expiry.

## Test people

To write in phase 1: one generated person per role (owner, manager, Captain, staff, accountant, head office), plus an AI client acting for each.

## How the data is made

To write: the generator, its seed, and the command that imports it.
