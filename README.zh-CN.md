# Skill Garden

[English](README.md) | [**简体中文**](README.zh-CN.md)

**让人轻松使用，让 AI 轻松发现。**

Skill Garden 是一个结构化的 AI Skill（技能）集合，旨在帮助用户方便地浏览、理解和复用技能，同时让 AI Agent 能够以更低的上下文成本发现、评估并加载合适的能力。

> 重视质量，而非数量；注重实用价值，而非新奇感。

## 按领域浏览

| 领域 | 内容范围 |
|---|---|
| [软件开发](skills/software-development/) | 编码、架构设计、问题排查、代码审查、测试与 DevOps |
| [设计与创意](skills/design-creativity/) | 视觉设计、图像生成、品牌设计、UI/UX 与创意创作 |
| [效率与生活](skills/productivity-life/) | 计划管理、学习、沟通及日常工作流 |
| [研究与知识](skills/research-knowledge/) | 调研、分析、知识管理与信息提取 |
| [工具与自动化](skills/tools-automation/) | 浏览器、文件处理、自动化、API 与工具协作 |

## 查找 Skill

- 浏览 [`skills/`](skills/) 目录下的各领域技能。
- 查看机器可读的技能目录：[ `catalog/skills.json`](catalog/skills.json)。
- 查看面向 AI Agent 的使用说明：[ `AGENTS.md`](AGENTS.md)。
- 阅读 [AI 发现与激活指南](docs/ai-discovery.md)，了解推荐的技能发现和调用流程。

## Skill 元数据

每个 Skill 都是一个独立目录，并以符合 [Agent Skills](https://agentskills.io/) 格式的 `SKILL.md` 作为入口文件。`SKILL.md` 中的 frontmatter 是该技能元数据的唯一事实来源；机器可读目录由这些文件生成，不应手动维护重复的元数据。

每个 Skill 有两个相互独立的分类维度：

- **来源（Source）**：`original`（原创）、`adapted`（改编）、`curated`（精选）。
- **成熟度（Maturity）**：`draft`（草稿）、`tested`（已测试）、`verified`（已验证）。

只有在许可证和来源条款允许的情况下，才会在本仓库中重新分发第三方 Skill 的完整内容。否则，我们只保留必要的发现信息和原始项目链接，不复制其技能正文。

## 参与贡献

欢迎提交 Skill 或改进建议。请先阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md)、[Skill 模板](toolkit/SKILL_TEMPLATE.md)和[质量检查清单](toolkit/quality-checklist.md)。

## 许可证

除非某个 Skill 目录另有说明，仓库级材料采用 MIT License。第三方 Skill 仍遵循其各自的许可证及署名要求。
