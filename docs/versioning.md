# Versioning and maintenance

Use skill-local `metadata.version` as a string when a stable release identifier is useful. Git history remains the authoritative repository change history.

Keep `SKILL.md` compatible with Agent Skills. Keep custom metadata optional under `metadata`. Avoid dependencies on repository-level files unless installation instructions explicitly require them. Prefer relative links.

When changing triggers, workflows, required tools, or safety boundaries, update the description/body and test representative tasks. Reassess maturity after substantive changes.

Do not silently remove a skill with existing users. Discuss deprecation, identify a replacement when possible, and review impact before removal.
