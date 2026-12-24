---
title: "What are Agent Skills and How Agents Use Them?"
source: "Daily Dose of Data Science"
date: 2026-04-03
topic: llm-usage
tags: [agent-skills, progressive-disclosure, context-engineering, mcp, coding-agents]
link: "https://blog.dailydoseofds.com/p/what-are-agent-skills-and-how-agents"
gmail_thread: "19d502c907f384b3"
---

## Summary

Avi Chawla explains how Agent Skills (the SKILL.md format Anthropic opened as a standard in December 2025, since adopted by Codex, Gemini CLI, Copilot, Cursor, JetBrains Junie and 30+ others) keep context small. Skills load in three tiers: a one-line advert at startup, the full instructions when a task matches, and reference files or scripts only when needed. A second piece contrasts MCP with a traditional API-gateway setup: one protocol between AI clients and any tool instead of bespoke integrations.

## Key takeaways

- Progressive disclosure is the whole trick: 30 workflows loaded up front would cost about 150,000 system-prompt tokens; as skills, startup costs about 3,000 (roughly 100 tokens of name plus description each), with a matched skill's body kept under about 5,000 tokens / 500 lines.
- Skill selection is plain LLM reasoning over the descriptions, with no embeddings or classifier, so the `description` field decides whether a skill ever fires; write it as "when to use this".
- Skills are not tools: tools perform an action and return a result, skills inject procedure that changes how the agent approaches the task. Scripts in a skill run via bash and only their output enters context.
- Discovery paths: `.claude/skills/` or the cross-agent `.agents/skills/` in the project, `~/.claude/skills/` for personal skills, plus bundled and plugin sources; a skill folder may hold `scripts/`, `references/` and `assets/`.
- Skills and MCP are separate layers: MCP gives connectivity (tools, data), skills give know-how (workflows, safety checks before destructive calls), so either can change without touching the other.

## Links

- [Agent Skills specification](https://agentskills.io/) — Home of the open SKILL.md standard: frontmatter fields, folder layout and the agents that support it. (not read: fetch limit)
- The issue also links Google ADK's `SkillToolset` (list_skills, load_skill, load_skill_resource tools), community repositories with 1,300+ skills and the publisher's nine-part MCP course (fundamentals, JSON-RPC, a local client, sampling, security and sandboxing, framework integrations) only through tracking redirects. (not read: fetch limit)

## Packages and tools

- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's agent framework; ships a `SkillToolset` that implements three-tier skill loading. · area: ai-llm

## Worth learning next

- Turning your team's runbooks (deploys, Kafka consumer resets, incident checklists) into SKILL.md files with sharp descriptions.
- Measuring context use per skill and keeping bodies short by moving detail into `references/`.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/what-are-agent-skills-and-how-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d502c907f384b3)
