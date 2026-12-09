#!/usr/bin/env python3
"""Validate that Engineering Mentor stays independent of stack specialist plugins.

Checks (see docs/integrations/stack-specialists.md):
  1. Neither plugin manifest declares a dependency on another plugin.
  2. No vendored framework documentation lives in this repository.
  3. Every file that references a specialist plugin's skills (e.g. `node-mentor:`)
     states the reference is conditional ("installed" / "when available").

Exit code 0 on success, 1 on any violation.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECIALISTS = ("node-mentor",)
SCAN_DIRS = ("skills", "agents", "rules", ".agents", "context", "docs", "README.md")
SKIP_PARTS = {"tests", "evals", "__pycache__", ".git", "_to_delete"}
CONDITIONAL = re.compile(r"\binstalled\b|when available|is available|if available", re.IGNORECASE)
DOC_DIR_NAMES = {"official-documentation"}
# Framework-doc fingerprints: NestJS chapters use Angular-docs markers like `@@filename(` and `@@switch`.
DOC_MARKERS = ("@@filename(", "@@switch")


def iter_files():
    for entry in SCAN_DIRS:
        path = ROOT / entry
        if path.is_file():
            yield path
        elif path.is_dir():
            for p in path.rglob("*"):
                if p.is_file() and not (SKIP_PARTS & set(p.relative_to(ROOT).parts)):
                    yield p


def main() -> int:
    problems: list[str] = []

    for manifest in (ROOT / "plugin.json", ROOT / ".claude-plugin" / "plugin.json"):
        if manifest.exists():
            data = json.loads(manifest.read_text(encoding="utf-8"))
            if data.get("dependencies"):
                problems.append(f"{manifest.relative_to(ROOT)}: declares dependencies {data['dependencies']}; Engineering Mentor must install standalone")

    for p in ROOT.rglob("*"):
        if p.is_dir() and p.name in DOC_DIR_NAMES and not (SKIP_PARTS & set(p.relative_to(ROOT).parts)):
            problems.append(f"{p.relative_to(ROOT)}: vendored framework documentation belongs in a stack specialist plugin")

    for f in iter_files():
        if f.suffix not in {".md", ".json", ".yaml", ".yml"}:
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        rel = f.relative_to(ROOT)
        if any(m in text for m in DOC_MARKERS):
            problems.append(f"{rel}: contains framework-documentation markup; keep official docs in the specialist plugin")
        for name in SPECIALISTS:
            if f"{name}:" in text and not CONDITIONAL.search(text):
                problems.append(f"{rel}: references `{name}:` without stating it is conditional (\"when installed\")")

    if problems:
        print("FAIL: stack independence")
        for msg in problems:
            print(f"  - {msg}")
        return 1
    print("PASS: Engineering Mentor is independent of stack specialists (no dependencies, no vendored docs, conditional references only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
