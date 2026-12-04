# Contributing

## Principles
- Practical value over novelty; quality over quantity.
- A skill solves a recognizable, reusable task.
- State triggers, exclusions, inputs, workflow, outputs, and failure handling.
- Keep metadata accurate and instructions easy for both people and agents to follow.
- Never include secrets, private data, or unlicensed third-party content.

## Add a skill
1. Choose the best-fit domain under `skills/`; discuss new top-level domains before adding them.
2. Create `skills/<category>/<skill-name>/SKILL.md` from [the template](toolkit/SKILL_TEMPLATE.md).
3. Match frontmatter `name` to the directory name.
4. Set source and maturity honestly. New work normally starts as `draft`.
5. Add only useful supporting files under the skill directory.
6. Run `python toolkit/scripts/validate_skills.py` and `python toolkit/scripts/build_catalog.py`.
7. Submit a PR describing purpose, sample tasks, tests, limitations, and license.

## Provenance and licensing
- `original`: authored for this repository.
- `adapted`: materially modified from an identified upstream work; preserve attribution and confirm adaptation/distribution rights.
- `curated`: selected third-party work. Redistribute full content only when permitted; otherwise keep discovery metadata and an upstream link, not a copied body.
- Public availability is not permission to redistribute.

## Maturity
- `draft`: not systematically tested.
- `tested`: representative tasks tested; limitations recorded.
- `verified`: multiple scenarios tested and reviewed for safety and consistency.

See [quality checklist](toolkit/quality-checklist.md).
