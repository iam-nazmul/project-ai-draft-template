#!/usr/bin/env python3
"""Split the two big specs into per-section files for parallel editing, and join them back.

  python3 tools/spec_split.py split <dir>   # writes <dir>/br/NN-*.md and <dir>/arch/NN-*.md
  python3 tools/spec_split.py join <dir>    # rebuilds business-requirements.md and architecture.md

Split points: in business-requirements.md every "## " heading; in architecture.md every "## " heading,
and inside "## API operations" every "### Mxx " heading. Joining concatenates the files in name order,
so a new file (for example br/20-m18.md) is placed by its number.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40]


def split(target: Path) -> None:
    for name, sub in (("business-requirements.md", "br"), ("architecture.md", "arch")):
        text = (ROOT / name).read_text(encoding="utf-8")
        pattern = r"^(?=## )" if sub == "br" else r"^(?=## )|^(?=### M\d\d )"
        chunks = re.split(pattern, text, flags=re.M)
        out = target / sub
        out.mkdir(parents=True, exist_ok=True)
        for i, c in enumerate(chunks):
            if not c:
                continue
            head = c.splitlines()[0].lstrip("# ") if c.startswith("#") else "top"
            (out / f"{i * 10:03d}-{slug(head)}.md").write_text(c, encoding="utf-8")
        print(f"{name}: {len([c for c in chunks if c])} files in {out}")


def join(target: Path) -> None:
    for name, sub in (("business-requirements.md", "br"), ("architecture.md", "arch")):
        files = sorted((target / sub).glob("*.md"))
        text = "".join(f.read_text(encoding="utf-8") for f in files)
        if not text.endswith("\n"):
            text += "\n"
        (ROOT / name).write_text(text, encoding="utf-8")
        print(f"{name}: joined {len(files)} files")


if __name__ == "__main__":
    cmd, d = sys.argv[1], Path(sys.argv[2])
    split(d) if cmd == "split" else join(d)
