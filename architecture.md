# Architecture

How the restaurant operations platform is built: the stack, the contracts every client and AI agent uses, and the catalogues the code seeds. Written from `platform-context.md` and `business-requirements.md`.

State: **to write (phase 1).** The stack is proposed here by the agent and accepted by the user before phase 2.

## System

To write: the deployables, the modules inside them, and how screens, MCP clients and integrations reach the same service layer.

## Stack

To write: language, framework, database, queue, hosting, and why each was chosen. Each row records the date its version was checked.

## Request pipeline

To write: authentication, location scope, permission, approval policy, audit, idempotency, errors — the same for a screen call and an MCP tool call.

## MCP server

To write: transport, authentication of AI clients, how a tool call acts on behalf of a person, which tools need approval, how AI actions are marked in the audit.

## Approval policy

To write: which actions need a person's approval, who approves, limits as settings, and what an AI may do alone.

## Integrations

| System | Direction | Purpose | Contract |
| --- | --- | --- | --- |

## API operations

| Operation | Method and path | Channels | Permission | Feature |
| --- | --- | --- | --- | --- |

## MCP tools

| Tool | Kind | Permission | Approval | Input | Output | Calls | Feature |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Events

To write: every event with its producer, payload and consumers.

## Scheduled jobs

To write: every job with its schedule and feature (POS sync, 7shifts sync, certification expiry alerts, payroll period close ...).

## Permission catalogue

| Permission | Module | Sensitive | Seeded roles |
| --- | --- | --- | --- |

## Settings catalogue

| Key | Type | Default | Feature |
| --- | --- | --- | --- |
