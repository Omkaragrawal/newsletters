---
title: "AI Resources of the Week #17: agent infrastructure, browser automation, and AI deployment"
source: "Dan's AI Notes"
date: 2026-09-28
topic: ai-engineering
tags: [agents, agent-infrastructure, browser-automation, mcp, deployment]
link: "https://dankornas.substack.com/p/ai-resources-of-the-week-17-agent"
gmail_thread: "1a0e7b72b71a2b6d"
---

## Summary

A weekly shortlist of five open-source repos for AI builders plus a book pick. Themes: self-hosting agent harnesses behind one API, declaring AI services in YAML, a DOM-first headless browser for agents, an OAuth connector gateway for SaaS access, and a reference autonomous drone platform. Each entry is one paragraph; the repo links in the mail were tracking redirects that could not be resolved, so they are listed by name only.

## Key takeaways

- A connector gateway that handles OAuth once and exposes provider actions via SDK, CLI, MCP, HTTP or OpenAPI saves wiring each SaaS integration per agent.
- Browser agents can skip layout and paint for pure DOM queries; a DOM-first headless browser renders only when an operation needs it.
- Declarative (YAML) definitions of chat APIs, RAG pipelines, agents and MCP servers cut glue code and let one file run locally or in deployment.
- Packaging a console, a Responses-compatible API and a runner in one container is a simple way to self-host several agent harnesses.

## Links

- [HarnessRouter/harnessrouter](https://github.com/HarnessRouter/harnessrouter) — self-hosted console, Responses-compatible API and runner for agent harnesses in one Docker container (not read: from issue text).
- hanyeol/model-compose — declarative Python project to run chat APIs, RAG, agents and MCP servers from YAML (not read: from issue text).
- lexmount/moli — Rust headless browser for AI agents that does layout and paint only when needed (not read: from issue text).
- oomol-lab/open-connector — open-source connector gateway exposing user-authorised SaaS actions to agents (not read: from issue text).
- swarm-subnet/Langostino — ROS 2-based reference platform for building autonomous drones (not read: from issue text).
- Retrieval Augmented Generation, The Seminal Papers — book pick on operating RAG in production (not read: from issue text).
- [AI Resources of the Week #17](https://dankornas.substack.com/p/ai-resources-of-the-week-17-agent) — the post itself.

## Worth learning next

- OAuth token brokering for agents acting on user accounts.
- Trade-offs of DOM-only vs rendered browsing for agent web tasks.

## Source

- Issue on the web: https://dankornas.substack.com/p/ai-resources-of-the-week-17-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e7b72b71a2b6d)
