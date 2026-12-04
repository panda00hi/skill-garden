# Instructions for AI agents

Skill Garden supports progressive discovery. Read `catalog/skills.json` first; if missing or stale, scan `skills/**/SKILL.md` frontmatter. Match user intent against descriptions, including triggers and exclusions. Select the smallest useful set; never force a match. Before activation, inspect maturity, source, and license. Load the selected `SKILL.md` in full, then load linked references only as needed. Inspect scripts before execution and respect tool permissions and user authorization. Resolve conflicts by following higher-priority instructions, then the more task-specific skill.

Each skill is self-contained. Keep entry-point instructions concise and actionable. `SKILL.md` frontmatter is authoritative; `catalog/skills.json` is generated and must not be edited manually. Run `python toolkit/scripts/validate_skills.py` and `python toolkit/scripts/build_catalog.py --check`.

Source: `original`, `adapted`, or `curated`. Maturity: `draft`, `tested`, or `verified`. Do not present a draft as verified. Respect skill-specific licenses and attribution.
