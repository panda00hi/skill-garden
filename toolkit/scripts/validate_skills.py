#!/usr/bin/env python3
"""Validate Skill Garden metadata and basic structure without dependencies."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
SOURCES = {"original", "adapted", "curated"}
MATURITY = {"draft", "tested", "verified"}

def main():
    categories = {x["id"] for x in json.loads((ROOT / "catalog/categories.json").read_text())["categories"]}
    errors, paths = [], sorted(SKILLS.glob("**/SKILL.md"))
    for path in paths:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT).as_posix()
        if not text.startswith("---\n") or "\n---" not in text[4:]:
            errors.append(f"{rel}: malformed frontmatter")
            continue
        fm = text[4:text.find("\n---", 4)]
        def field(pattern):
            match = re.search(pattern, fm, re.M)
            return match.group(1).strip().strip("'\\\"") if match else None
        name = field(r"^name:\s*(.+)$")
        category = field(r"^  category:\s*(.+)$")
        source = field(r"^  source:\s*(.+)$")
        maturity = field(r"^  maturity:\s*(.+)$")
        description = re.search(r"^description:\s*(.+)$", fm, re.M)
        if name != path.parent.name:
            errors.append(f"{rel}: name must match directory")
        if not description or not description.group(1).strip():
            errors.append(f"{rel}: description is required")
        if category not in categories:
            errors.append(f"{rel}: unknown category")
        if source not in SOURCES:
            errors.append(f"{rel}: invalid source")
        if maturity not in MATURITY:
            errors.append(f"{rel}: invalid maturity")
        if len(text.splitlines()) < 12:
            errors.append(f"{rel}: skill body is too short")
    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        return 1
    print(f"validated {len(paths)} skill(s)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
