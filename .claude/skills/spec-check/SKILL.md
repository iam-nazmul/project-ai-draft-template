---
name: spec-check
description: Run the mechanical consistency checks over the platform specs (feature ids, rule numbering, operations, MCP tools, permissions, settings, tasks rows, app notes) and explain the results. Use before merging any docs change or when the specs might have drifted.
---

# Check the specs

Run from the docs repository root:

```
python3 tools/spec_check.py
```

It prints the counts (modules, features, rules, operations, MCP tools, permissions, settings, task rows), then warnings and errors, and exits 1 on any error.

- **Errors** must be fixed before a merge: unknown feature ids, broken rule numbering, unknown permissions or settings, duplicate operation or tool ids, missing or duplicate task rows, test ranges that do not match rule counts, attribution lines.
- **Warnings** are judgement calls: a permission never used, a setting no rule names, a feature with no operation or MCP tool, a write tool with no approval column. Fix them or say in the pull request why they stay.

For a deeper review than the script can do, use the `spec-reviewer` agent on the changed sections.
