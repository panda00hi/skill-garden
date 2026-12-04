#!/usr/bin/env python3
"""Build catalog/skills.json from SKILL.md frontmatter using Python stdlib."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
CATALOG = ROOT / "catalog" / "skills.json"

def parse_frontmatter(text):
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---", 4)
    if end < 0:
        raise ValueError("unterminated YAML frontmatter")
    data, section, folded = {}, None, None
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  ") and section == "metadata":
            key, sep, value = line.strip().partition(":")
            if sep:
                data["metadata"][key] = value.strip().strip("'\\\"")
            continue
        key, sep, value = line.partition(":")
        if not sep:
            continue
        key, value = key.strip(), value.strip()
        if key == "metadata":
            data["metadata"], section = {}, "metadata"
        elif value == ">":
            data[key], folded, section = "", key, None
        else:
            data[key], section = value.strip("'\\\""), None
    # Folded descriptions are contiguous indented lines.
    if folded:
        block = text[4:end].splitlines()
        start = next(i for i, line in enumerate(block) if line.startswith(folded + ":"))
        parts = []
        for line in block[start + 1:]:
            if not line.startswith("  "):
                break
            parts.append(line.strip())
        data[folded] = " ".join(parts)
    return data

def build():
    items = []
    for path in sorted(SKILLS.glob("**/SKILL.md")):
        raw = parse_frontmatter(path.read_text(encoding="utf-8"))
        meta = raw.get("metadata", {})
        tags = [x.strip() for x in meta.get("tags", "").split(",") if x.strip()]
        items.append({
            "name": raw.get("name", ""),
            "title": raw.get("title", raw.get("name", "")),
            "description": re.sub(r"\\s+", " ", raw.get("description", "")).strip(),
            "category": meta.get("category", ""),
            "source": meta.get("source", ""),
            "maturity": meta.get("maturity", ""),
            "path": path.relative_to(ROOT).as_posix(),
            "tags": tags
        })
    return {"schema_version": 1, "generated_by": "toolkit/scripts/build_catalog.py", "skills": items}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rendered = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not CATALOG.exists() or CATALOG.read_text(encoding="utf-8") != rendered:
            print("catalog is stale; run python toolkit/scripts/build_catalog.py")
            return 1
        print("catalog is up to date")
        return 0
    CATALOG.parent.mkdir(parents=True, exist_ok=True)
    CATALOG.write_text(rendered, encoding="utf-8")
    print("wrote catalog/skills.json")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
