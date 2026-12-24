---
title: "build your info agent 101"
source: "Staying Ahead"
date: 2026-06-11
topic: llm-usage
tags: [managed-agents, personal-agents, scheduled-agents, claude-api, cron]
link: "https://newsletter.stayingahead.com/p/let-your-agent-read-this"
gmail_thread: "19eb6b8ca9c44e3d"
---

## Summary

A walkthrough for building a personal information agent on Anthropic's Claude Managed Agents. Each morning it searches the web on three chosen topics, compares the results with yesterday's briefing and emails a short digest at 7 AM. It covers the three API objects (agent, environment, session), a cron-driven Python runner, the costs, where the setup breaks, and alternatives such as Claude Code Routines, headless Claude Code on a VPS, or GitHub Actions. The code itself is shown as images in the email.

## Key takeaways

- Managed Agents setup: create the agent once (model, system prompt, tools) and keep its ID, create an environment once (container and network config), then start a new session on each run.
- The built-in toolset (`agent_toolset_20260401`) gives bash, file operations, web search, web fetch, grep and glob. API keys stay in a credential vault and are pulled at runtime.
- Cost is normal token rates plus $0.08 per session-hour. A 2-4 minute daily run on three topics costs about $1-3 a month; the author spent $2.10.
- Sessions are stateless, so a JSON file with yesterday's briefing is the only memory between runs. No database is needed.
- Limits: it only sees the open web (add MCP servers for Slack, Notion or GitHub), sessions take 10-20 s to start, and cost grows with topics and full-page fetches.
- Three topics was the sweet spot: two felt thin and five was too much to read. Spend more effort on the spec than on the SDK.

## Links

- [Claude Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview) — Anthropic's docs for hosted agents: agent definitions, environments, sessions, built-in tools and credential handling. (not read: fetch limit)

## Packages and tools

- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) — Anthropic's hosted agent runtime with sandboxed containers, a credential vault and built-in tools. · area: ai-llm
- [anthropic (Python SDK)](https://github.com/anthropics/anthropic-sdk-python) — Used to create the agent and environment and to start a session each day. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Alternative path: run `claude -p` headless from cron on a VPS, or use Routines for built-in scheduling. · area: ai-llm
- [Resend](https://resend.com/) — Email API option for sending the briefing. · area: http-networking
- [Postmark](https://postmarkapp.com/) — Transactional email option for sending the briefing. · area: http-networking
- [GitHub Actions](https://github.com/features/actions) — Scheduled-workflow alternative; each run is a cold checkout. · area: devops-infra

## Worth learning next

- Build the same daily briefing with the Node.js Anthropic SDK and a cron job or a Kubernetes CronJob.
- Add an MCP server so the agent can read a private source, such as GitHub issues.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/let-your-agent-read-this
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eb6b8ca9c44e3d)
