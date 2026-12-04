# Repository organization

## Primary organization: user intent
The top-level directory answers "What kind of task does this skill help with?" It does not encode ownership.

- `software-development`: coding, architecture, debugging, review, testing, DevOps.
- `design-creativity`: visual design, image generation, branding, UI/UX, art direction.
- `productivity-life`: planning, learning, communication, everyday workflows.
- `research-knowledge`: research, analysis, knowledge management, extraction.
- `tools-automation`: browser, files, automation, APIs, tool workflows.

Start with these broad domains. Add subcategories only when browsing becomes difficult; avoid a top-level folder for every narrow topic.

## Independent metadata dimensions
Source: `original`, `adapted`, `curated`. Maturity: `draft`, `tested`, `verified`. Neither dimension is a directory layer.

## Self-contained skill
```
skill-name/
  SKILL.md
  references/   # optional detailed guidance
  assets/       # optional templates/static resources
  scripts/      # optional executable helpers
```
Do not add empty folders. Link supporting files relatively from `SKILL.md`.
