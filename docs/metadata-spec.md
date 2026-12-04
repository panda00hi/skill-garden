# Metadata specification

Use the open Agent Skills `SKILL.md` convention. See https://agentskills.io/ for the current format and compatibility details.

Each skill requires YAML frontmatter:
- `name`: lowercase hyphenated identifier, matching its directory.
- `description`: capability plus concrete trigger conditions and important exclusions.
- `metadata.category`: an ID in `catalog/categories.json`.
- `metadata.source`: `original`, `adapted`, or `curated`.
- `metadata.maturity`: `draft`, `tested`, or `verified`.

Optional metadata includes `tags`, `author`, `version`, `upstream`, and `license`. Keep custom fields under `metadata`; do not duplicate standard fields.

A good description tells an agent what the skill does, when it should trigger, and when it should not. Avoid generic phrases and keyword stuffing.

`SKILL.md` is the per-skill source of truth. `catalog/skills.json` is generated for lightweight discovery; never maintain it by hand.
