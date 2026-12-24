---
title: "The Anatomy of OpenClaw"
source: "System Design One"
date: 2026-06-08
topic: ai-engineering
tags: [openclaw, agent-architecture, agent-memory, personal-agents, agent-security]
link: "https://newsletter.systemdesign.one/p/openclaw-architecture"
gmail_thread: "19ea711559cad872"
---

## Summary

Neo Kim's issue #151 explains how OpenClaw, the open-source autonomous agent that runs on your own machine, is built. The LLM is the brain and OpenClaw is the hands: an always-on Node.js Gateway coordinates messaging channels, the model, tools and memory, so the agent keeps working after you close the chat. The free part covers the Gateway, the channel adapter layer, the LLM tool loop with automatic compaction, the plugin system, three-layer memory and how long tasks are handled; the sections on the end-to-end message path, failure modes, security risks and building your own are for paying members only.

## Key takeaways

- The Gateway is a long-running Node.js daemon (port 18789) that authenticates senders, finds or creates the session, assembles context, runs the tool loop and routes the reply; persistence is what makes scheduling, alerts and memory possible.
- Each messaging platform is a channel adapter plugin that normalises messages (identity key, content, metadata, attachments), so security policies like allowlists and mention-gating apply once for all platforms.
- Risky tool calls are intercepted for human approval: a shell command such as deleting log files waits for a yes over Telegram and does nothing if you don't answer.
- Memory is split into short-term (recent part of the session file), long-term (all sessions indexed in a local database and searched before each answer) and standing notes (Markdown you write, read every time).
- Context overflow is handled by compaction: when the window fills, the conversation is summarised and the summary replaces the raw history.
- For long jobs, acknowledge and report back later, write state to a workspace file to resume across sessions, run cron jobs in isolated sessions, and split slow work into batches because a single tool call that runs too long times out.

## Links

- [OpenClaw](https://github.com/openclaw/openclaw) — The open-source personal agent the issue dissects. (not read: fetch limit)
- [ClawHub](https://clawhub.com/) — Registry of 5,400+ Markdown skills that OpenClaw can install. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted, model-agnostic autonomous agent with a Node.js gateway, channel plugins, skills and Markdown memory · area: ai-llm
- [ClawHub](https://clawhub.com/) — Skill registry for OpenClaw · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Runs local models that OpenClaw can use instead of cloud APIs · area: ai-llm
- [Tailscale](https://tailscale.com) — Private network for reaching the Gateway's Control UI from a phone or laptop · area: devops-infra

## Worth learning next

- Channel adapter pattern for normalising webhook and WebSocket inputs in a Node.js service
- Human-in-the-loop approval for destructive tool calls in agents
- Designing short-term vs long-term agent memory with compaction

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/openclaw-architecture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea711559cad872)
