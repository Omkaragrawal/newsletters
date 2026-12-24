---
title: "The Race to Build a Personal AI Agent (And Why Nobody Has Won Yet)"
source: "Peter Yang (Behind the Craft)"
date: 2026-05-06
topic: llm-usage
tags: [personal-agents, openclaw, claude-code, codex, ai-tools]
link: "https://creatoreconomy.so/p/the-race-to-build-a-personal-ai-agent-openclaw-hermes-claude-codex-gemini"
gmail_thread: "19dfda157fe6c6a5"
---

## Summary

Peter Yang tested OpenClaw, Hermes, Claude Code, Codex and Gemini as personal "chief of staff" agents for a few months. He lists ten capabilities a good personal agent needs, scores each product honestly against them, and shares his current stack: Hermes for everyday email, calendar and doc work, Codex and Claude Code for building.

## Key takeaways

- Ten capabilities he looks for: email/calendar/docs, any API/MCP/CLI, recurring and triggered tasks, memory, web plus mobile, text and voice, a pleasant personality, computer and browser use, reliability, and data safety. No product has all ten yet.
- Reliability is the deciding factor: he spends about 10% of his OpenClaw time fixing it (lost permissions, broken updates), and switched daily use to Hermes because it breaks less and reports what it is doing.
- Claude Code has the best personality and strong agentic skills, but uptime (around 98%), silently failing routines and tighter rate limits hurt it as an always-on agent.
- Codex wins on its desktop app, generous GPT 5.5 limits and computer use, but has no mobile app, and 80% of his agent use is on mobile.
- Pick one or two agents and commit; migrating between agents is its own productivity trap.

## Links

- [Hermes Agent](https://hermes-agent.nousresearch.com/) — Nous Research's open-source personal agent that runs in chat apps and turns repeated workflows into reusable skills (not read: fetch limit).

## Packages and tools

- [OpenClaw](https://www.npmjs.com/package/openclaw) — Open-source personal agent that lives in messaging apps, very flexible but high-maintenance · area: ai-llm
- [Hermes Agent](https://hermes-agent.nousresearch.com/) — Nous Research's personal agent, more reliable than OpenClaw in the author's week of testing · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's agentic coding tool, now with routines, remote control and chat channels · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent with a desktop app and app connectors · area: ai-llm
- [Gemini](https://gemini.google.com) — Google's assistant with native Workspace read access and Gemini Live voice and video · area: ai-llm

## Worth learning next

- Designing scheduled and triggered agent tasks with alerts on failure, so routines don't break silently.
- MCP connectors for Google Workspace and how they scope access.

## Source

- Issue on the web: https://creatoreconomy.so/p/the-race-to-build-a-personal-ai-agent-openclaw-hermes-claude-codex-gemini
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dfda157fe6c6a5)
