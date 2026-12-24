---
title: "Impressions from visiting OpenAI, Anthropic, & Cursor"
source: "The Pragmatic Engineer"
date: 2026-06-30
topic: llm-usage
tags: [cloud-agents, background-agents, coding-agents, codex, claude-code, ai-industry]
link: "https://newsletter.pragmaticengineer.com/p/impressions-from-visiting-openai"
gmail_thread: "19f19967ce3e782b"
---

## Summary

Gergely Orosz reports on visits to OpenAI, Anthropic and Cursor in San Francisco. The free part of the email covers the first of four themes in full: coding agents moving from developers' laptops to the cloud, seen in Anthropic's Claude Managed Agents and Slack mentions, OpenAI's acquisition of Ona (formerly Gitpod), Cursor's cloud agents and new iOS app, and Peter Steinberger's Crabbox for OpenClaw. The other themes (over 95% of non-engineers at OpenAI using Codex, engineering work shifting to building agent environments, and Coinbase cutting spend per token) are only previewed; the rest of the post is paywalled.

## Key takeaways

- Cloud agents remove per-machine setup (MCP servers, skills), avoid tool context-switching, run in parallel, and keep long tasks going without a laptop staying open; all three labs expect demand to grow sharply.
- Cloud agents have no human in the loop to "complain" to: Cursor has the model periodically "confess" the warnings and friction it hit, and routes those reports to the infra team to fix the agent environment.
- Long-running agents bring classic distributed-systems problems, such as moving an agent's execution to another node when its node dies mid-task.
- Cursor lets you send a local plan to a cloud agent, move a running agent to the cloud, and pull the session back locally to test before merging.
- Why now, per the author: models got good enough to code autonomously (around Opus 4.5 / GPT-5.4), MCP and skills matured, context windows reached about 1M tokens, and clouds have far more GPU capacity.
- Developer environment companies are becoming agent infrastructure: OpenAI bought Ona because cloud development environments are a ready-made sandbox for agents that work over hours or days.

## Links

- [Claude Managed Agents](https://claude.com/blog/claude-managed-agents) — Anthropic's hosted service for running long-lived agents, which the Claude Platform team built over about six months. (not read: fetch limit)
- [Crabbox](https://github.com/openclaw/crabbox) — Peter Steinberger's project for running OpenClaw agents in cloud sandboxes instead of on a local machine. (not read: fetch limit)
- [OpenAI to acquire Ona](https://openai.com/index/openai-to-acquire-ona) — OpenAI's announcement: Ona's persistent, secure cloud environments will let Codex work continue beyond one device or session. (not read: fetch limit)
- [Cursor for iOS](https://cursor.com/blog/ios-mobile-app) — Cursor's mobile app, built on cloud agents that run in isolated VMs with full dev environments and iterate toward merge-ready PRs. (not read: fetch limit)

## Packages and tools

- [Claude Managed Agents](https://claude.com/platform/claude-managed-agents) — Anthropic's hosted runtime for long-running agents. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent. · area: ai-llm
- [Crabbox](https://github.com/openclaw/crabbox) — Cloud sandboxes for running OpenClaw agents in parallel. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used by most non-engineers at OpenAI. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, contrasted with Slack-triggered cloud runs. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor with cloud agents and an iOS app. · area: ai-llm

## Worth learning next

- Designing a job runner for long-lived agents: checkpointing, resuming on another node, and leases (similar to durable execution engines).
- Sandboxed cloud dev environments (containers or microVMs) as an agent runtime, and how to give them scoped credentials.
- Measuring and cutting LLM spend per token at the platform level.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/impressions-from-visiting-openai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f19967ce3e782b)
