---
title: "Hermes Agent Masterclass"
source: "Daily Dose of Data Science"
date: 2026-05-14
topic: ai-engineering
tags: [agent-memory, agent-skills, self-improving-agents, gepa, agent-architecture]
link: "https://blog.dailydoseofds.com/p/hermes-agent-masterclass"
gmail_thread: "19e2326c70f0e404"
---

## Summary

A hands-on guide to Nous Research's open-source Hermes Agent, which combines runtime skill learning, layered persistent memory and an optional offline optimisation pipeline. It explains the single-agent core loop, the SOUL.md identity file, three memory tiers, agent-written skills with progressive disclosure, a background "Curator" that prunes skills, and GEPA for evolving skills from execution traces. The second half sets up three isolated profiles (programmer that delegates to Claude Code, deep researcher, designer), each with its own Telegram bot, and schedules a daily digest with the built-in cron.

## Key takeaways

- Split agent memory by cost: a tiny always-in-prompt layer (MEMORY.md capped at 2,200 chars, USER.md at 1,375 chars, consolidated when ~80% full), full-text search over every past session in SQLite FTS5, and optional external memory providers for depth.
- Skills are Markdown files with YAML frontmatter loaded by progressive disclosure: names and descriptions only (~3k tokens for the catalogue), full body when needed, reference files on demand.
- The agent writes a new skill after complex tasks (5+ tool calls), after recovering from errors, or after a user correction; patching is preferred over rewrites because it costs fewer tokens.
- Skill libraries need garbage collection: unused 30 days -> stale, 90 days -> archived, plus an LLM review pass; never auto-delete, snapshot before each pass, and let users pin critical skills.
- Agents grade themselves too kindly, so evaluate skills offline from execution traces (GEPA: evolutionary search, LLM-as-judge rubrics, hard gates like 100% tests passing and <15KB skills), shipping the winner as a PR, for roughly $2-10 per run.
- A hard cap of 90 turns per task, shared with subagents, stops runaway loops from silently burning credits.
- Memory written mid-session goes to disk at once but only enters the system prompt next session (frozen snapshot), which keeps the prompt cache stable.

## Links

- [Hermes memory providers](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers) — Docs for the eight pluggable external memory backends that run alongside built-in memory; only one is active at a time, with prefetch before each turn and sync after. (not read: fetch limit)
- [hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution) — Companion repo holding the offline GEPA pipeline that evaluates and evolves Hermes skills and opens PRs with the best variant. (not read: fetch limit)
- [How to beat GRPO without touching model weights](https://www.dailydoseofds.com/p/how-to-beat-grpo-without-touching-model-weights/) — The newsletter's earlier piece on GEPA, prompt evolution as an alternative to RL fine-tuning. (not read: fetch limit)
- [Hermes Skills Hub](https://hermes-agent.nousresearch.com/docs/skills) — Official skills catalogue (687 skills in 18 categories, including Anthropic and LobeHub contributions); any GitHub repo can be added as a tap. (not read: fetch limit)

## Packages and tools

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Open-source self-improving personal agent with layered memory, self-written skills, profiles, messaging gateway and built-in cron. · area: ai-llm
- [hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution) — Offline GEPA optimisation pipeline for Hermes skills. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Messaging-first open-source personal agent used as the comparison point. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent CLI, used as the execution backend for the programmer profile. · area: ai-llm
- [OpenRouter](https://openrouter.ai) — Multi-provider model API used to call an image model from a designer skill. · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Local model runner that Hermes can route to. · area: ai-llm
- [Modal](https://modal.com) — Serverless compute, one of six execution backends for agent commands. · area: devops-infra
- [Daytona](https://github.com/daytonaio/daytona) — Sandboxed dev environments, another execution backend. · area: devops-infra

## Worth learning next

- Design a tiered memory store (small pinned facts + FTS search + vector store) for a Node.js agent service.
- Trace-based evaluation of prompts and skills (GEPA, LLM-as-judge rubrics) before reaching for fine-tuning.
- Sandboxing agent tool execution in Docker or remote runners with per-task budgets.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hermes-agent-masterclass
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e2326c70f0e404)
