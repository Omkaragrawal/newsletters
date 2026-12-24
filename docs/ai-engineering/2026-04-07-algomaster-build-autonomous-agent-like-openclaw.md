---
title: "How to build an autonomous AI agent like OpenClaw (from scratch)"
source: "AlgoMaster"
date: 2026-04-07
topic: ai-engineering
tags: [ai-agents, openclaw, agent-skills, agent-memory, tool-calling]
link: "https://blog.algomaster.io/p/how-to-build-an-autonomous-ai-agent-like-openclaw"
gmail_thread: "19d662c0da2098e2"
---

## Summary

A guest post by Ashish Bamania that rebuilds a small version of OpenClaw, "Tiny-OpenClaw", in Python to show how such personal agents are put together. It splits the agent into eight parts: a Telegram channel adapter, a per-user session manager, a ReAct-style agent runtime, a JSON key-value memory, a SOUL.md personality file, Skills folders, a skill loader and a context builder, and gives full code for each against the Anthropic Messages API. Three skills are built (date/time, save a note to memory, Playwright browser use); full system access is deliberately left out for safety.

## Key takeaways

- A personal agent is mostly plumbing: a channel adapter normalises chat messages, sessions keyed by `channel:client_id` keep histories apart and are persisted to disk, and the runtime is a bounded loop.
- Skills are folders with a `SKILL.md` (name and description added to the system prompt) and a handler exposing tool schemas plus an `execute` function; the loader maps each tool call back to the owning skill, so the model decides when to use them.
- The context builder rebuilds the system prompt every turn from SOUL.md, skill descriptions, saved user facts and the current time, which is how a stateless model "remembers" preferences.
- Cap the tool loop (five rounds here) so a model that keeps calling tools without an answer can't spin forever; catch tool exceptions and return them as results.
- Trim tool outputs before they enter context (page text cut to 3,000 to 5,000 characters) and split replies to fit channel limits (Telegram's 4,096 characters).
- Giving an agent full file-system and shell access is the risky part of OpenClaw; leave it out unless you sandbox it.

## Links

- [OpenClaw](https://openclaw.ai/) — The open-source autonomous assistant reachable from WhatsApp, Telegram and other chat apps that the post re-creates. (not read: fetch limit)
- [Agent Skills](https://agentskills.io/home) — The open format for packaging instructions, scripts and resources an agent loads for a specific task. (not read: fetch limit)
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) — The reason-act-observe loop the agent runtime follows. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted personal AI agent with chat-app channels, memory and skills. · area: ai-llm
- [uv](https://github.com/astral-sh/uv) — Fast Python package and venv manager used to set up the project. · area: build-tooling
- [httpx](https://github.com/encode/httpx) — Async Python HTTP client used to call the Anthropic API. · area: http-networking
- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) — Telegram Bot API wrapper used for the chat channel with long polling. · area: utilities
- [Playwright](https://www.npmjs.com/package/playwright) — Headless Chromium automation behind the browse, click, fill and read tools. · area: testing
- [Redis](https://github.com/redis/redis) — Suggested drop-in replacement for the JSON memory store. · area: databases-orms

## Worth learning next

- Port the same eight-part design to Node.js (Telegraf or grammY, the Anthropic SDK and Playwright) as a side project.
- Sandboxing agent tools (containers, allow-lists) before giving an agent file or shell access.

## Source

- Issue on the web: https://blog.algomaster.io/p/how-to-build-an-autonomous-ai-agent-like-openclaw
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d662c0da2098e2)
