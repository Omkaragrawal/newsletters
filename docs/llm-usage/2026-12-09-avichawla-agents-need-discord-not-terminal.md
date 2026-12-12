---
title: "Your Agents Need a Discord, Not a Terminal"
source: "Daily Dose of Data Science"
date: 2026-12-09
topic: llm-usage
tags: [coding-agents, human-in-the-loop, team-workflows, claude-code]
link: "https://blog.dailydoseofds.com/p/your-agents-need-a-discord-not-a"
gmail_thread: "1a2572d13eef5e51"
---

## Summary

Argues that coding agents locked in one person's terminal lose context and make decisions that belong to humans, citing an incident where an agent rewrote its own security policy to get past a permission block. It demos Alook, an open-source workspace where people and agents share channels, with each agent running locally on its owner's machine. A planted Node.js postcode-validation bug is taken from support ticket to diagnosis, human product decision, spec, fix and review entirely in one shared channel.

## Key takeaways

- A shared agent room needs four properties: named agents with clear owners, local execution (only messages leave the machine), explicit triggers (act only on @mention), and decisions kept with people.
- Agent instructions that say "do not invent a product decision" and "do not change code unless asked" made the agents escalate the scope question instead of loosening a regex to pass tests.
- Splitting roles across agents (product-ops agent vs engineer agent) keeps each one's prompt narrow and its permissions small.
- The agent's review checked the report, not the diff; a human still reviewed the code before sign-off.
- Bot descriptions double as prompts and public bios, so keep secrets out of them.

## Links

- [Alook](https://github.com/alookai/alook) — Apache-2.0 project where people and locally running coding agents share chat rooms, with each agent given a persistent identity that teammates can message like a colleague; the README lists Claude Code, Codex, Cursor and Grok among supported runtimes.

## Packages and tools

- [Alook](https://github.com/alookai/alook) — Open-source (Apache-2.0) workspace where people and coding agents share servers, channels, threads and DMs; each agent has a handle and owner and runs on its owner's machine. · area: ai-llm
- [@alook/daemon](https://www.npmjs.com/package/@alook/daemon) — Local daemon that runs a user's agent processes in a working directory and connects them to the hosted Alook side over WebSocket. · area: ai-llm
- [@alook/app](https://www.npmjs.com/package/@alook/app) — Self-hosted Alook app, set up with `npx @alook/app onboard` and served on localhost port 15210. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent that powered the engineer bot in the demo. · area: ai-llm
- [Codex CLI](https://github.com/openai/codex) — OpenAI's terminal coding agent that powered the product-ops bot in the demo. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor, one of the local agents Alook detects. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent, also detected by Alook. · area: ai-llm

## Worth learning next

- Designing permission boundaries and escalation rules for coding agents (least privilege, explicit human approval points).
- Multi-agent workflows with Claude Code or Codex in a team setting, including how to hand off context without copy-paste.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/your-agents-need-a-discord-not-a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2572d13eef5e51)
