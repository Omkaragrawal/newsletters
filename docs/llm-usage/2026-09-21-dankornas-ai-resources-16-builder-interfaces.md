---
title: "AI Resources of the Week #16: AI builder interfaces, agent workflows, and research systems"
source: "Dan's AI Notes"
date: 2026-09-21
topic: llm-usage
tags: [generative-ui, coding-agents, mcp, agent-skills, open-source]
link: "https://dankornas.substack.com/p/ai-resources-of-the-week-16-ai-builder"
gmail_thread: "1a0c3a5af56f2a0e"
---

## Summary

A short weekly list of five open-source repos for AI builders, plus a book pick: a generative UI framework, a local-first agent desktop client, a research-lifecycle web app, a math MCP server and a macOS inventory of what coding assistants load. Each entry gets a one-paragraph description and the same advice: open it with one concrete question about what you could apply this week.

## Key takeaways

- Generative UI can be constrained to your own component library: OpenUI generates model instructions from the components you allow and renders the model's streamed output progressively as live UI.
- Agent tools work better as small typed operations than as one big solver; Jacobian exposes searchable, typed math operations over MCP so results can be passed step to step.
- Coding assistants load more than you think (skills, commands, subagents, plugins, MCP servers); Loadout puts personal and project configuration in one view and shows usage from session logs.
- Long research or delivery workflows benefit from durable artifacts and human approval gates at each hand-off, the pattern Polaris uses from literature survey to paper review.

## Links

- [thesysdev/openui](https://github.com/thesysdev/openui) — Renderer-agnostic generative UI framework that turns an allowed component set into model instructions and progressively renders the model's UI language (not read: from issue text).
- [Stack-Cairn/LiveAgent](https://github.com/Stack-Cairn/LiveAgent) — Local-first desktop agent client with multi-model chat, local file operations, command execution, memory and scheduled tasks (not read: from issue text).
- [ZJU-REAL/Polaris](https://github.com/ZJU-REAL/Polaris) — Web app that carries research artifacts from literature survey through ideas, experiments, writing and review with human approval gates (not read: from issue text).
- [morluto/jacobian](https://github.com/morluto/jacobian) — MCP server and math library offering searchable, typed operations with bounded contracts for agents (not read: from issue text).
- [migsilva89/loadout](https://github.com/migsilva89/loadout) — macOS app that inventories the skills, commands, subagents, plugins and MCP servers coding assistants load, with usage from session logs (not read: from issue text).
- Data-Oriented Programming in Java (book) — the issue's slower-reading pick (not read: from issue text; only a redirect link).

## Packages and tools

- [OpenUI](https://github.com/thesysdev/openui) — Generative UI framework for structured, streamed model-built interfaces · area: frontend-ui
- [LiveAgent](https://github.com/Stack-Cairn/LiveAgent) — Local-first AI agent desktop client · area: ai-llm
- [Polaris](https://github.com/ZJU-REAL/Polaris) — Open-source research lifecycle app with approval gates · area: ai-llm
- [Jacobian](https://github.com/morluto/jacobian) — Typed math operations for agents over MCP · area: ai-llm
- [Loadout](https://github.com/migsilva89/loadout) — Inventory of coding-assistant configuration on macOS · area: cli-terminal

## Worth learning next

- Audit which MCP servers, skills and rules your own coding agent loads per project.
- Try designing agent tools as small typed operations with explicit contracts.

## Source

- Issue on the web: https://dankornas.substack.com/p/ai-resources-of-the-week-16-ai-builder
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c3a5af56f2a0e)
