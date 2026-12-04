# Skill Garden

[**English**](README.md) | [简体中文](README.zh-CN.md)

**Human-friendly. AI-discoverable.**

Skill Garden is an organized collection of reusable AI skills. It is designed for people to browse and reuse skills easily, and for AI agents to discover, evaluate, and load the right capability with minimal context overhead.

> Quality over quantity. Practical value over novelty.

## Explore by domain

| Domain | Scope |
|---|---|
| [Software Development](skills/software-development/) | Coding, architecture, debugging, code review, testing, DevOps |
| [Design & Creativity](skills/design-creativity/) | Visual design, image generation, branding, UI/UX, creative work |
| [Productivity & Life](skills/productivity-life/) | Planning, learning, communication, and everyday workflows |
| [Research & Knowledge](skills/research-knowledge/) | Research, analysis, knowledge management, information extraction |
| [Tools & Automation](skills/tools-automation/) | Browser, files, automation, APIs, and tool workflows |

## Find a skill

- Browse the domain directories under [`skills/`](skills/).
- Read [`catalog/skills.json`](catalog/skills.json) for the machine-readable catalog.
- Read [`AGENTS.md`](AGENTS.md) for instructions intended for AI agents.
- Read [AI discovery](docs/ai-discovery.md) for the recommended discovery and activation flow.

## Skill metadata

Every skill is a self-contained directory with a `SKILL.md` entry point using the [Agent Skills](https://agentskills.io/) format. The `SKILL.md` frontmatter is the source of truth. The catalog is generated from those files; do not maintain duplicate metadata by hand.

Each skill has two independent classifications:

- **Source**: `original`, `adapted`, or `curated`.
- **Maturity**: `draft`, `tested`, or `verified`.

A third-party skill is only redistributed when its license and source terms permit it. Otherwise, the collection may contain discovery metadata and a link to the original source, not a copied skill body.

## Contribute

See [`CONTRIBUTING.md`](CONTRIBUTING.md), the [skill template](toolkit/SKILL_TEMPLATE.md), and the [quality checklist](toolkit/quality-checklist.md).

## License

Repository-level materials are licensed under the MIT License unless a skill directory states otherwise. Individual third-party skills retain their own licenses and attribution requirements.
