---
title: "Your New Job Is to Onboard AI Agents: How AI Native Companies Actually Operate"
source: "Peter Yang (Behind the Craft)"
date: 2026-03-04
topic: llm-usage
tags: [ai-native-teams, ai-adoption, agent-skills, coding-agents, product-engineering]
link: "https://creatoreconomy.so/p/your-new-job-is-to-onboard-ai-agents"
gmail_thread: "19cb943c094c34a2"
---

## Summary

Peter Yang argues that onboarding and managing AI agents is now part of every role, and shows how three AI-native companies do it. Linear treats agents as assignable teammates across the whole product loop (customer feedback, specs, tickets, execution) while a human stays accountable. Ramp grades every employee's AI proficiency on four levels and pushes adoption with open access, visible wins, office hours, token-usage tracking and AI-building interviews. Factory, a 55-person company, hires product engineers who steer agents, scores codebases for agent readiness, and encodes expertise into reusable markdown skill files.

## Key takeaways

- Fix recurring feedback by encoding it once (a skill, a lint rule, an automated review step) instead of repeating it; Ramp's line is "your job is to automate your job".
- Linear's flow: agents summarise every customer conversation, create and de-duplicate issues, split specs into tickets and now open most tickets; bugs and small features go straight to agents (Codex, Cursor), larger ones to engineers running Claude Code with the Linear MCP for issue context.
- Ramp's ladder: L0 occasional ChatGPT, L1 tweaks GPTs and internal tools, L2 builds an app that automates part of their job, L3 builds AI infrastructure and skills for others. The aim is to move everyone up one level.
- Ramp's adoption levers: no token or budget limits, a shared skills repository, public channels and all-hands demos, AI office hours with dedicated champions, per-person token tracking, and a build-something round in PM interviews. Ramp says it shipped 500+ features in 2025 with 25 PMs.
- Factory's product engineers read agent traces, fix bad decisions as governance (skill updates, lint rules, automations) rather than code, and review only PRs that agents flag as high-risk.
- Get the codebase agent-ready first: Factory rates repos on five maturity levels and says most teams should aim for level 3, "Standardized".
- Default every developer to one managed agentic coding tool, add an async cloud agent for small fixes, and let PMs and designers ship small changes through agents.

## Links

- [Linear](https://linear.app/) — Issue-tracking product whose team runs agent-first workflows, as the example company. (not read: fetch limit)
- [Linear MCP server](https://linear.app/docs/mcp) — Linear's MCP server, which lets coding agents such as Claude Code pull issue context and update issues. (not read: fetch limit)
- [Ramp](https://ramp.com/) — Finance-automation company used as the company-wide adoption example. (not read: fetch limit)
- [Factory](https://factory.ai/) — Maker of the Droid coding agents, used as the built-around-agents example. (not read: fetch limit)
- [Factory agent readiness levels](https://docs.factory.com/agent-readiness/overview) — Factory's framework for scoring how well a codebase supports autonomous agents across five maturity levels. (not read: fetch limit)
- [Factory skills docs (PM, frontend UI, data analyst, internal tools and vibe coding skills)](https://docs.factory.com/harness/skills) — The five example skill files linked in the post (a product-management skill with a PRD template and 11-star framework, a frontend UI integration skill, an AI data analyst skill, an internal-tools skill with access control and audit logging, and a vibe-coding prototyping skill) now redirect to Factory's general skills documentation. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used at Linear for complex features and pushed at Ramp for every role. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor with an async background agent for small fixes. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, assigned bugs and small features at Linear. · area: ai-llm
- [Devin](https://devin.ai/) — Async cloud coding agent suggested for one-shot small changes. · area: ai-llm
- [Factory Droid](https://factory.ai/) — Factory's coding agent that runs its internal skills. · area: ai-llm

## Worth learning next

- Writing agent skill files and AGENTS.md/CLAUDE.md conventions for a Node.js backend repo.
- What makes a codebase agent-ready: tests, linting, typed boundaries and reproducible local setup.
- Wiring MCP servers (issue tracker, docs) into a coding agent workflow.

## Source

- Issue on the web: https://creatoreconomy.so/p/your-new-job-is-to-onboard-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb943c094c34a2)
