# Tools

Small scripts for repeated local and CI steps. Run them from this repository's root. A tool needed by a build row is added by the first `tasks.md` row that needs it and listed here.

| Tool | Added by | Run | What it does |
| --- | --- | --- | --- |
| `spec_check.py` | Phase 0 | `python3 tools/spec_check.py` | Mechanical consistency checks over the specs: feature ids, rule numbering, operations, MCP tools (and their approval column), permissions, settings, `tasks.md` rows and app notes. The `spec-check` workflow runs it on every pull request. |
| `spec_split.py` | Phase 0 | `python3 tools/spec_split.py split <dir>` / `join <dir>` | Splits `business-requirements.md` and `architecture.md` into parts for parallel editing by several agents, and joins them back. |
| `setup-workspace` | Phase 0 | `sh tools/setup-workspace` | Clones the code repositories listed in `workspace/repos.txt` beside this one and writes the workspace root: `AGENTS.md`, `CLAUDE.md`, the handover pointer, the skills and review agents in `.claude/`, and the preview launch file `.claude/launch.json`. |

Expected later, once the stack is accepted (phase 1 names them, a setup row adds them): a local stack starter (`dev-up`), a rule-test check (every rule of a built feature has a test `F-Mxx-yy-Rn`), a contract check (`architecture.md` against the backend's API and MCP contracts), a screen crawler for `ui-check`, a demo-data importer, and a 7shifts export reader for the migration.
