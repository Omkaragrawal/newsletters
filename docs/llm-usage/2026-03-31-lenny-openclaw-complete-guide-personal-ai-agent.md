---
title: "OpenClaw: The complete guide to building, training, and living with your personal AI agent"
source: "Lenny's Newsletter"
date: 2026-03-31
topic: llm-usage
tags: [openclaw, personal-agents, agent-security, prompt-injection, agent-permissions, agent-costs]
link: "https://www.lennysnewsletter.com/p/openclaw-the-complete-guide-to-building"
gmail_thread: "19d43f1cf7c60dbd"
---

## Summary

Guest post by Claire Vo (How I AI, ChatPRD) on setting up and living with OpenClaw, the open-source, always-on personal agent you message over Telegram, WhatsApp or Slack. It explains the architecture (a local gateway, agents with their own workspaces, cron jobs and a 30-minute heartbeat, self-installed skills), where to run it safely, the onboarding steps, the Markdown files that define each agent, six starter workflows, her nine-agent "team", and a frank section on security and cost (she is heading to about $1,000 a month in API spend).

## Key takeaways

- Never install OpenClaw on a work or personal computer in use: it can read every file, run commands and install software. Use a hosted service, a VPS, or a dedicated machine with a fresh admin account and its own Gmail address.
- Each agent's behaviour lives in plain Markdown in its workspace: AGENTS.md (core instructions and memory), SOUL.md (persona and boundaries), IDENTITY.md, TOOLS.md (how to use tools) and USER.md; editing these is how you fix it.
- Several narrow agents beat one generalist: `openclaw agents add <name>` gives each its own identity, tools, crons and workspace, like separate employees with scoped access.
- Treat everything it reads as a prompt-injection vector: don't put it in group chats, spell out in SOUL/TOOLS how it may contact the outside world, and start with read-only tokens (Gmail, GitHub PATs, Linear).
- Run `openclaw update` and `openclaw security audit` on a schedule, keep secrets in `.openclaw/.env`, and read a community skill's SKILL.md before installing it.
- Cost scales with always-on agents: direct API billing is most reliable but priciest; moving some agents to a subscription or cheaper models cuts spend, though weaker models may resist prompt injection less well.

## Links

- [OpenClaw](https://openclaw.ai/) — Project site and installer (`curl -fsSL https://openclaw.ai/install.sh | bash`) for the open-source personal agent. (not read: fetch limit)
- [OpenClaw docs](https://docs.openclaw.ai/) — Reference pages on channels, agents and tools that the author recommends reading first. (not read: fetch limit)
- [ClawHub](https://clawhub.com/) — Community skill registry; the author advises reading each SKILL.md before running anything from it. (not read: fetch limit)
- [Telegram bot setup via BotFather](https://core.telegram.org/bots/tutorial) — Telegram's guide to creating the bot used as the chat channel. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted, always-on personal AI agent with a message gateway, multi-agent workspaces, crons and skills · area: ai-llm
- [gog](https://github.com/steipete/gogcli) — CLI for Gmail, Google Calendar and Drive, used as an OpenClaw skill · area: cli-terminal
- [Exa](https://exa.ai/) — Search and people-enrichment API the author uses for research and lead enrichment · area: ai-llm
- [Brave Search API](https://brave.com/search/api/) — Default web search provider bundled with OpenClaw · area: ai-llm
- [Obsidian](https://obsidian.md/) — Markdown notes app used as a shared workspace with agents · area: utilities
- [Telegram](https://telegram.org/) — Beginner-friendly chat channel for talking to agents · area: utilities
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Used to debug or repair a broken OpenClaw setup, since it's just files and JSON config · area: ai-llm

## Worth learning next

- Threat-model an always-on agent: which tokens are read-only, what it can send externally, and how injected instructions from web pages or email are contained.
- Cron plus heartbeat scheduling for agents, compared with queue-driven workers in a Node.js backend.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/openclaw-the-complete-guide-to-building
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d43f1cf7c60dbd)
