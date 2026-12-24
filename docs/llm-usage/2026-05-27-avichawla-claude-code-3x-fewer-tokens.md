---
title: "Claude Code used 3x fewer tokens with just one change!"
source: "Daily Dose of Data Science"
date: 2026-05-27
topic: llm-usage
tags: [claude-code, context-engineering, token-usage, docker, active-learning]
link: "https://blog.dailydoseofds.com/p/claude-code-used-3x-fewer-tokens"
gmail_thread: "19e6656c2ac11f16"
---

## Summary

A mixed issue. The lead item (sponsored by InsForge) explains why coding agents burn tokens discovering a backend through many separate MCP calls, and how a single structured "backend context" call cut one RAG-app build from 10.4M to 3.7M tokens. Short explainers follow on Docker's client/host/registry architecture and on active learning for labelling data. It opens with a free DeepLearning.AI course on Generative UI built on CopilotKit.

## Key takeaways

- Claude Code re-sends the whole conversation every turn, so each extra discovery call (tables, auth providers, buckets, edge functions, RLS policies) costs more than the last; front-load the backend topology in one cheap call instead.
- Some facts (like auth provider config) are not queryable at all, so the agent guesses and the mistake shows up later as a runtime error, followed by expensive retries with the full growing context.
- Smarter models can use more tokens, not fewer: the issue cites MCPMark V2 showing ~60% more backend token use after a model upgrade, because they try harder to fill gaps.
- Tool design for agents: narrowly scoped skills that load only when relevant, and CLI commands that return structured JSON with meaningful exit codes so retries are targeted.
- `docker run` = pull image if missing, create container, add a read-write filesystem layer, attach a network interface, start; client, daemon and registry can sit on different machines.
- Active learning: label a small slice, train a model that gives confidence scores, label its low-confidence predictions, repeat; the whole loop depends on well-calibrated confidence.

## Links

- [Claude Code used 3x fewer tokens with just one change!](https://blog.dailydoseofds.com/p/claude-code-used-3x-fewer-tokens) — The issue on the web, with the full InsForge test setup and diagrams (not read: fetch limit).
- Generative UI course by DeepLearning.AI and CopilotKit — Free course on agents that return UI (controlled components, declarative A2UI layouts, open-ended HTML/SVG in a sandboxed iframe) via the AG-UI protocol; the email only had a tracking link (not read: failed).

## Packages and tools

- [InsForge](https://github.com/InsForge/InsForge) — Open-source, self-hostable backend (auth, Postgres, storage, edge functions, model gateway) that exposes its whole topology to agents in one ~500-token CLI call; sponsor of the lead item · area: devops-infra
- [CopilotKit](https://github.com/CopilotKit/CopilotKit) — Open-source framework for in-app agents and Generative UI with React, Next.js, Angular and Vue SDKs · area: ai-llm
- [Docker](https://www.docker.com/) — Container platform explained in the issue (client, daemon host, registry) · area: devops-infra

## Worth learning next

- Measure tokens per task in your own Claude Code sessions and compare MCP discovery calls with a single schema or context dump.
- Model calibration (reliability diagrams) before relying on confidence scores for active learning or routing.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/claude-code-used-3x-fewer-tokens
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6656c2ac11f16)
