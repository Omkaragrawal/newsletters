---
title: "[New] Generative UI for Agents"
source: "Daily Dose of Data Science"
date: 2026-01-28
topic: ai-engineering
tags: [generative-ui, ai-agents, mcp-apps, agent-design, react]
link: "https://blog.dailydoseofds.com/p/new-generative-ui-for-agents"
gmail_thread: "19c010d28cb9db51"
---

## Summary

A short explainer on Generative UI: letting an agent render real interface components (cards, confirmation dialogs, tables, progress indicators) instead of only replying with chat text. It stresses that this is not the model writing raw HTML; developers pre-build components and the agent chooses one and fills in data at runtime. It describes three flavours (static, declarative, open-ended), the protocol layers that move UI intent and user decisions between agent and frontend (A2UI, MCP Apps, AG-UI), and points to CopilotKit's open-source React stack, which the post promotes.

## Key takeaways

- Agents that run workflows, call tools and pause for approval need UI, not just a chat thread: a weather tool should return a weather card, and a sensitive action should render a confirmation dialog and wait for the user.
- Prefer pre-built components that the agent selects and fills over model-generated HTML; you keep control of look, behaviour and safety.
- Three flavours trade control for flexibility: static (agent fills fixed components), declarative (agent assembles from a component registry), open-ended (agent returns iframes or raw HTML, most flexible and least controlled).
- Keep layers separate: A2UI and MCP Apps describe what the agent wants to render, AG-UI handles real-time two-way sync between agent and frontend, and your app owns rendering, so you can swap agent frameworks without touching UI code.

## Links

- [Generative UI (CopilotKit)](https://github.com/CopilotKit/generative-ui) — CopilotKit's open-source examples and playground for static, declarative and open-ended generative UI with AG-UI, A2UI and MCP Apps. (not read: fetch limit)
- [The Developer's Guide to Generative UI in 2026](https://www.copilotkit.ai/blog/the-developer-s-guide-to-generative-ui-in-2026) — CopilotKit's longer guide to the same patterns and protocols, part of the resources week the post mentions. (not read: fetch limit)

## Packages and tools

- [CopilotKit](https://github.com/CopilotKit/CopilotKit) — Open-source React stack for agent UIs with AG-UI, A2UI and MCP Apps support and integrations for LangGraph, CrewAI and Mastra. · area: ai-llm
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui) — Protocol for streaming events and state between an agent backend and a frontend. · area: ai-llm
- [A2UI](https://github.com/google/A2UI) — Declarative spec for agents to describe UI to render from a component catalogue. · area: ai-llm

## Worth learning next

- Human-in-the-loop approval steps in your own agents (pause, render a confirmation, resume with the user's decision).
- Streaming agent state to a frontend over SSE or WebSockets from a Node.js backend.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/new-generative-ui-for-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c010d28cb9db51)
