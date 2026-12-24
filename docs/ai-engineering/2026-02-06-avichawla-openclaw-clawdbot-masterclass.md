---
title: "OpenClaw/Clawdbot Masterclass"
source: "Daily Dose of Data Science"
date: 2026-02-06
topic: ai-engineering
tags: [ai-agents, openclaw, agent-skills, automation, multi-agent]
link: "https://blog.dailydoseofds.com/p/openclawclawdbot-masterclass"
gmail_thread: "19c30027e28e5771"
---

## Summary

A short issue introducing a video masterclass on OpenClaw (formerly Clawdbot), the fast-growing open-source personal agent. The video builds three always-on "AI employees" (a coder that writes and reviews code, a deep researcher that compiles web reports, and a designer that makes images) and walks through setup, the Telegram hookup, the project layout, custom skills, cron automation and scaling to ten bots. The issue also suggests MiniMax as a cheaper agentic model to power the bots. The sponsored InsForge section is left out; the issue is mainly a pointer to the video, so detail is light.

## Key takeaways

- OpenClaw bots run as long-lived agents reached through a chat app (Telegram here), each with its own role, skills and schedule, rather than one-off chat sessions.
- Two ways to make an agent act on its own: cron jobs fire a set task at fixed times, while a heartbeat wakes the agent regularly to check whether anything needs doing. Pick based on whether the work is scheduled or event-driven.
- Agent abilities come mostly from skills, packaged instructions and tools that can be pulled from a large community skill repository; review a third-party skill before installing it, since it runs with the agent's access.
- Running several specialised bots (code, research, design) needs a clear project structure and per-bot configuration, plus a cost plan; cheaper agentic models such as MiniMax are suggested for always-on use.

## Links

- [OpenClaw/Clawdbot Masterclass (post with video)](https://blog.dailydoseofds.com/p/openclawclawdbot-masterclass) — The issue's web version, which embeds the video covering how OpenClaw works, installation, the Telegram connection, project structure, skills, cron jobs vs heartbeats and scaling from one bot to ten. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://www.npmjs.com/package/openclaw) — Open-source, self-hosted personal AI agent (formerly Clawdbot) driven through chat apps, extended with skills and scheduled with cron and heartbeats. · area: ai-llm
- [MiniMax](https://www.minimax.io/) — Model provider whose agentic coding model is suggested as a cheaper engine for always-on bots. · area: ai-llm
- [Telegram Bot API](https://core.telegram.org/bots/api) — Chat interface used to talk to and control the bots. · area: ai-llm

## Worth learning next

- How agent schedulers work (cron triggers vs heartbeat polling) and how to make scheduled agent runs idempotent, the same problem as scheduled jobs in a Node.js backend.
- Sandboxing and permission scoping for agents that run third-party skills with access to your machine and accounts.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/openclawclawdbot-masterclass
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c30027e28e5771)
