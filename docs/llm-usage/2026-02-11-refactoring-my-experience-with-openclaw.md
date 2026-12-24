---
title: "My experience with OpenClaw 🦞"
source: "Refactoring"
date: 2026-02-11
topic: llm-usage
tags: [openclaw, ai-agents, agent-memory, personal-assistant]
link: "https://refactoring.fm/p/my-experience-with-openclaw"
gmail_thread: "19c4bb856aa8176c"
---

## Summary

Luca Rossi writes up two weeks of heavy use of OpenClaw (formerly Moltbot/Clawdbot), the open-source AI assistant you install on a machine and connect to your tools. He calls it his most transformative AI experience since ChatGPT and explains why: not new capability, but packaging. File-based memory, heartbeats/cron jobs and chat-app access (Telegram, WhatsApp) come built in, plus subagents and community plugins. The free part covers what it is and what he uses it for; the sections on security and his three theses (AI as labour vs software, "MCPs are dead", personal leverage) are paid.

## Key takeaways

- OpenClaw's edge is UX, not new powers: everything could be duct-taped onto Claude Code, but memory, scheduled heartbeats and chat integration out of the box make it an assistant rather than a coding agent (his iPhone analogy: three ordinary parts that together cross a line).
- The useful mental model is a direct report: give tasks, recurring duties and a reporting cadence, then improve it through feedback.
- High-leverage uses for a small-company owner: morning briefs, meeting prep from past meetings and email threads, auto-filed meeting notes, and glue work that would otherwise need n8n-style automations; it also migrated a Notion workspace to linked files.
- With broad tool access (email, Slack, transcripts, notes, Airtable) it handled one-sentence requests like drafting a partner agreement or finding the next sponsor's copy, because it could fetch the context itself.
- That breadth of access is also the risk surface; the author treats security as a real topic while saying many online takes on it are inaccurate (details paid).

## Links

- [OpenClaw](https://github.com/openclaw/openclaw) — The open-source personal AI assistant discussed in the essay. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted AI assistant with file-based memory, heartbeats/cron, chat-app control, subagents and plugins. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent the author compares OpenClaw with. · area: ai-llm
- [n8n](https://github.com/n8n-io/n8n) — Workflow automation tool whose glue jobs OpenClaw replaces for him. · area: devops-infra

## Worth learning next

- Least-privilege setups for always-on agents with mail and chat access: separate accounts, scoped tokens, approval steps.
- File-based agent memory and scheduled heartbeat patterns, and how they compare with MCP-based tool access.

## Source

- Issue on the web: https://refactoring.fm/p/my-experience-with-openclaw
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c4bb856aa8176c)
