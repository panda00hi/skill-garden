# AI discovery and activation

Skill Garden is designed for progressive discovery, not bulk prompt loading.

1. **Discover:** read `catalog/skills.json`; if absent or stale, scan skill frontmatter.
2. **Match:** compare the user's actual intent with descriptions, triggers, exclusions, prerequisites, and maturity. Do not match on isolated keywords alone.
3. **Activate:** read the selected `SKILL.md` in full. Follow its workflow. Load linked references only when needed.
4. **Combine carefully:** select the smallest useful set, resolve overlaps, and avoid incompatible instructions. Multiple skills are not automatically better.
5. **Report honestly:** do not imply a skill was used if only discovered; do not call draft skills verified. If none fits, proceed without one.

Examples: "Review this pull request" may match a code-review skill; "Create an expressive ink-style animal illustration" may match an art skill; "Plan a weekly learning routine" may match a planning skill. These are intent examples, not keyword rules.
