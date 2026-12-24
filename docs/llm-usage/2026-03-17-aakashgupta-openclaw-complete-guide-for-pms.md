---
title: "The Complete Guide to OpenClaw for PMs [EXCLUSIVE]"
source: "Product Growth (Aakash Gupta)"
date: 2026-03-17
topic: llm-usage
tags: [openclaw, personal-agents, ai-pm, automation, agent-security]
link: "https://www.news.aakashg.com/p/naman-pandey2-podcast"
gmail_thread: "19cfa03a1d0dc79c"
---

## Summary

A podcast episode and written guide on setting up OpenClaw, the open-source, model-agnostic personal agent, for product work. The free part covers why a proactive, locally running agent differs from chat LLMs, a three-command install, a step-by-step Slack app setup and the workspace file layout. The five PM automations (Slack knowledge base, stand-up summaries, competitive intelligence, voice-of-customer reports, bug routing by customer tier) and the security section are for paid subscribers.

## Key takeaways

- What sets OpenClaw apart: it is proactive (cron-style jobs run while you sleep), model-agnostic per use case (strong model for research, cheap fast one for replies) and runs locally, reading and writing files on your machine.
- Install is `npm install -g openclaw@latest` (needs Node.js 22+), then `openclaw onboard` to pick a provider, paste an API key and choose a channel (Slack socket mode for team use).
- Slack setup: create an app from scratch, enable Socket Mode to get an app token, add bot scopes (`chat:write`, `channels:history`, `channels:read`, `groups:history`, `groups:read`, `im:history`, `im:read`, `users:read`), install to get the `xoxb` bot token, then paste both tokens. Reinstall the app after every permission change or nothing persists.
- Everything lives in `~/.openclaw` as Markdown: `soul.md` (personality), `agents.md` (identity and safety rules), `user.md`, `memory.md` (survives restarts), `tools.md` and `heartbeat.md` (scheduled jobs). A local gateway dashboard on port 18789 shares state with the terminal.
- Skills versus tools, in Peter Steinberger's framing: tools are what the agent can do, skills are how it knows to do it.

## Links

- [Openclaw fka Moltbot fka ClawdBot - Your Complete Guide](https://www.news.aakashg.com/p/openclaw-guide) — The author's earlier explainer on what OpenClaw is and why it went viral; filed as [its own note](../llm-usage/2026-02-03-aakashgupta-openclaw-complete-guide-ai-update-12.md). (not read: fetch limit)
- [Slack API apps](https://api.slack.com/apps) — Where the guide starts: create the Slack app, enable Socket Mode and set bot token scopes. (not read: fetch limit)

## Packages and tools

- [openclaw](https://www.npmjs.com/package/openclaw) — Open-source, model-agnostic personal AI agent with scheduled jobs, Slack/chat channels and a local Markdown workspace · area: ai-llm
- [Slack Socket Mode](https://api.slack.com/apis/socket-mode) — Lets a bot receive Slack events over a WebSocket without a public HTTP endpoint · area: http-networking

## Worth learning next

- Scoping bot tokens and secrets for a self-hosted agent (least-privilege Slack scopes, where tokens are stored).
- Scheduling agent jobs safely: idempotent cron tasks and prompt-injection risk when an agent reads channels and web pages.

## Source

- Issue on the web: https://www.news.aakashg.com/p/naman-pandey2-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfa03a1d0dc79c)
