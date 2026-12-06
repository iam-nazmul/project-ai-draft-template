#!/usr/bin/env python3
"""Consistency checks across the platform specs.

Run from the docs repository root:  python3 tools/spec_check.py
Exit code 1 when an error is found. CI runs it on every pull request.

Works on skeleton documents too: a section with no rows is simply counted as zero.

Checks:
  - feature ids are unique, each has a Channels line and at least one rule
  - rules are numbered R1..Rn without gaps
  - every F-Mxx-yy that a document names exists, and every "F-Mxx-yy Rn" names an existing rule
  - operation ids and method+path are unique; MCP tool ids are unique; both name existing features
  - every permission used by an operation or tool is in the catalogue; unused catalogue entries warn
  - every MCP write tool says whether it needs approval
  - settings named in rules are catalogued; catalogued settings no rule names warn
  - once operations or tools exist, a feature with none warns
  - tasks.md has exactly one row per feature, test ranges match rule counts, row numbers are sequential
  - app notes only name existing features
  - no document carries an attribution line
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []
warnings: list[str] = []
FID = r"F-M\d\d-\d\d"


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def read(name: str) -> str:
    p = ROOT / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def section(text: str, heading: str) -> str:
    """Body of a '## heading' section, up to the next '## '."""
    m = re.search(rf"^## {re.escape(heading)}\s*$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def table_rows(text: str) -> list[list[str]]:
    """Data rows of every markdown table in text (header and separator rows skipped)."""
    rows, header_seen = [], False
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            header_seen = False
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
            header_seen = True
            continue
        if header_seen:
            rows.append(cells)
    return rows


br = read("business-requirements.md")
arch = read("architecture.md")
tasks = read("tasks.md")

# ---------------------------------------------------------------- features
features: dict[str, dict] = {}
parts = re.split(rf"^### ({FID}) (.*)$", br, flags=re.M)
for i in range(1, len(parts), 3):
    fid, title, body = parts[i], parts[i + 1].strip(), parts[i + 2]
    body = re.split(r"^##(?!#) |^### ", body, flags=re.M)[0]
    if fid in features:
        err(f"BR: duplicate feature {fid}")
    ch = re.search(r"^Channels: (.*)$", body, re.M)
    rules = [int(n) for n in re.findall(r"^- R(\d+)\.", body, re.M)]
    if not ch:
        err(f"BR: {fid} has no Channels line")
    if not rules:
        err(f"BR: {fid} has no rules")
    elif rules != list(range(1, len(rules) + 1)):
        err(f"BR: {fid} rules are not numbered R1..R{len(rules)}: {rules}")
    features[fid] = {"title": title, "rules": len(rules)}

modules = sorted({f[:5] for f in features})

docs = [("BR", br), ("ARCH", arch), ("TASKS", tasks), ("CONTEXT", read("platform-context.md"))]
for name, text in docs:
    for ref in sorted(set(re.findall(FID, text))):
        if ref not in features:
            err(f"{name}: names unknown feature {ref}")
    for ref, n in sorted(set(re.findall(rf"({FID})[ -]R(\d+)", text))):
        if ref in features and int(n) > features[ref]["rules"]:
            err(f"{name}: {ref} R{n} does not exist (feature has {features[ref]['rules']} rules)")

# ---------------------------------------------------------------- operations
ops: dict[str, str] = {}
paths: dict[tuple, str] = {}
perm_used: set[str] = set()
for cells in table_rows(section(arch, "API operations")):
    if len(cells) < 5:
        continue
    op = cells[0].strip("`")
    m = re.match(r"(GET|POST|PUT|PATCH|DELETE) `([^`]+)`", cells[1])
    if op in ops:
        err(f"ARCH: duplicate operation id {op}")
    ops[op] = cells[4]
    if m:
        key = (m.group(1), re.sub(r"\{[^}]+\}", "{}", m.group(2).split("?")[0]))
        if key in paths:
            err(f"ARCH: {op} and {paths[key]} share {m.group(1)} {m.group(2)}")
        paths[key] = op
    perm_used |= set(re.findall(r"`([a-z_]+\.[a-z_]+)`", cells[3]))

# ---------------------------------------------------------------- MCP tools
tools: dict[str, str] = {}
for cells in table_rows(section(arch, "MCP tools")):
    if len(cells) < 8:
        continue
    tool, kind, perm, approval, feat = cells[0].strip("`"), cells[1].lower(), cells[2], cells[3], cells[7]
    if tool in tools:
        err(f"ARCH: duplicate MCP tool {tool}")
    tools[tool] = feat
    perm_used |= set(re.findall(r"`([a-z_]+\.[a-z_]+)`", perm))
    if kind == "write" and not approval:
        err(f"ARCH: MCP write tool {tool} does not say whether it needs approval")

# ---------------------------------------------------------------- permissions
perm_cat = {c[0].strip("`") for c in table_rows(section(arch, "Permission catalogue")) if c and c[0]}
for p in sorted(perm_used - perm_cat):
    err(f"ARCH: permission {p} is used but not in the catalogue")
for p in sorted(perm_cat - perm_used):
    if f"`{p}`" not in br:
        warn(f"ARCH: catalogue permission {p} is never used")

# ---------------------------------------------------------------- settings
settings = {c[0].strip("`") for c in table_rows(section(arch, "Settings catalogue")) if c and c[0]}
named = set(re.findall(r"setting `([a-z_]+\.[a-z0-9_]+)`", br))
for s in sorted(named - settings):
    err(f"BR: setting {s} is not in the settings catalogue")
for s in sorted(settings):
    if f"`{s}`" not in br:
        warn(f"ARCH: setting {s} is not named in any rule")

# ---------------------------------------------------------------- coverage
if ops or tools:
    covered = set(re.findall(FID, " ".join(ops.values()) + " " + " ".join(tools.values())))
    covered |= set(re.findall(FID, section(arch, "Events") + section(arch, "Scheduled jobs")))
    for f, info in features.items():
        if f not in covered:
            warn(f"ARCH: {f} {info['title']} has no operation, MCP tool, event or job")

# ---------------------------------------------------------------- tasks
rows = [c for c in table_rows(section(tasks, "Rows")) if len(c) == 8 and c[0].isdigit()]
seen: dict[str, str] = {}
for i, (num, rid, _d, _r, _t, _c, tests, branch) in enumerate(rows, 1):
    if int(num) != i:
        err(f"TASKS: row number {num} out of sequence (expected {i})")
    if rid.startswith("F-"):
        if rid in seen:
            err(f"TASKS: {rid} appears twice")
        seen[rid] = num
        n = features.get(rid, {}).get("rules")
        ends = re.findall(r"-R(\d+)", tests)
        last = int(ends[-1]) if ends else 0
        if n is not None and last != n:
            err(f"TASKS: {rid} tests end at R{last} but the feature has {n} rules")
        if not branch.strip("`").startswith(rid.lower()):
            err(f"TASKS: {rid} branch {branch} does not start with {rid.lower()}")
if rows:
    for f in features:
        if f not in seen:
            err(f"TASKS: {f} has no row")

# ---------------------------------------------------------------- app notes
for p in ROOT.glob("*/architecture.md"):
    for ref in sorted(set(re.findall(FID, p.read_text(encoding="utf-8")))):
        if ref not in features:
            err(f"{p.parent.name}: names unknown feature {ref}")

# ---------------------------------------------------------------- attribution
for p in ROOT.rglob("*.md"):
    if ".git" in p.parts or "discovery" in p.parts or ".claude" in p.parts or p.name == "AGENTS.md":
        continue
    if re.search(r"Co-authored-by:|Generated with \[Claude", p.read_text(encoding="utf-8"), re.I):
        err(f"{p.relative_to(ROOT)}: contains an attribution line")

total_rules = sum(f["rules"] for f in features.values())
print(f"modules {len(modules)}, features {len(features)}, rules {total_rules}, operations {len(ops)}, "
      f"MCP tools {len(tools)}, permissions {len(perm_cat)}, settings {len(settings)}, task rows {len(rows)}")
for w in warnings:
    print("warning:", w)
for e in errors:
    print("error:", e)
sys.exit(1 if errors else 0)
