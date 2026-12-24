---
title: "[GUIDE] managed agents 101"
source: "Staying Ahead"
date: 2026-04-13
topic: ai-engineering
tags: [managed-agents, agent-harness, agent-infrastructure, agent-costs, claude-code]
link: "https://www.stayingahead.com/p/skip-the-loop"
gmail_thread: "19d86e8e468a5f02"
---

## Summary

Vaibhav Sisinty walks through Claude Managed Agents, then in beta: a hosted runtime where Anthropic runs the agent loop, tool execution, sandbox, file system and session state, so you only define the agent and the task. He explains the four building blocks (agent, environment, session, events), builds a small Python research agent that searches the web for a company's news and competitors and writes a markdown brief, and says when the plain Messages API is still the better choice. His take weighs the server-side session persistence against the per-hour runtime fee and the beta caveats. Three tools of the week open the issue.

## Key takeaways

- Managed Agents splits an agent into four parts: an Agent (model, system prompt, tools; created once and referenced by ID), an Environment (cloud container with bash, file read/write, web search and fetch), a Session (one running task) and Events (the real-time stream between app and agent).
- Agent and environment are reusable: each new input starts a new session on the same setup, with state kept server-side.
- Use the Messages API instead when you need tight control of each turn or want to intercept tool calls with your own logic; Managed Agents fits long-running tasks that touch files, bash and the web unattended.
- Runtime is billed at about $0.08 per session hour on top of tokens, so an agent running for hours can cost more in runtime than in tokens: do the maths before building something always-on.
- At launch multi-agent coordination, outcomes and memory were research previews needing separate access; don't put production-critical work on a beta.

## Links

- [Claude Managed Agents quickstart](https://platform.claude.com/docs/en/managed-agents/quickstart) — Install the Anthropic SDK, send the managed-agents beta header, create an agent (model, prompt, toolset) and a cloud or self-hosted environment, open a session, then open the event stream, send a `user.message` and handle `agent.message`, `agent.tool_use` and `session.status_idle` events while tools run inside the sandbox.
- [Cursor 3](https://cursor.com/blog/cursor-3) — Cursor's rebuilt interface centred on an Agents Window that runs several agents in parallel across local, cloud and remote SSH environments, with the classic IDE view kept alongside (not read: fetch limit).
- [Claude Code Unpacked](https://ccunpacked.dev/) — A reverse-engineered map of what happens inside Claude Code when you type: the agent loop, 50+ tools, multi-agent orchestration and unreleased features found in the source (not read: fetch limit).

## Packages and tools

- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) — Anthropic's hosted agent runtime with a sandboxed container, server-side sessions and event streaming (beta) · area: ai-llm
- [@anthropic-ai/sdk](https://www.npmjs.com/package/@anthropic-ai/sdk) — Anthropic's TypeScript SDK, which exposes the beta sessions and events APIs · area: ai-llm
- [Cursor](https://cursor.com/blog/cursor-3) — AI code editor; version 3 adds an Agents Window for parallel agents · area: ai-llm
- [Claudoscope](https://github.com/cordwainersmith/Claudoscope) — Open-source dashboard that tracks cost, sessions and usage across Claude Code runs · area: observability
- [Claude Code Unpacked](https://ccunpacked.dev/) — Site mapping Claude Code's internal agent loop and tools · area: ai-llm

## Worth learning next

- Build the same research agent with the TypeScript SDK in a Node.js service and stream session events to a client over SSE.
- Compare a managed agent runtime with a self-built loop on a container (Docker/Kubernetes) for cost and control.

## Source

- Issue on the web: https://www.stayingahead.com/p/skip-the-loop
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d86e8e468a5f02)
