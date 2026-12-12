---
title: "650+ tools. 36 layers. One map. We stopped guessing which AI agent tool to use. Here's how."
source: "AI Engineering Insider"
date: 2026-10-25
topic: ai-engineering
tags: [ai-agents, pgvector, sandboxing, mcp, architecture-decisions]
link: "https://aiengineeringinsider.substack.com/p/650-tools-36-layers-one-map-we-stopped"
gmail_thread: "1a1724880c0c809c"
---

## Summary

With more than 650 tools across 36 layers of the agentic stack and fast churn, the issue argues that teams need a method for choosing rather than a longer list. Every tool is sorted by layer, status (active, watch or legacy) and the single workload it is best for, then run through short top-to-bottom decision lists. It lists eight capabilities every production agent needs, the main 2026 shifts (graph-based frameworks, MCP and agent protocols, context engineering, test-time compute, agent identity and governance) and six recurring production blueprints. A paid 136-page guide is advertised; the free post holds the method.

## Key takeaways

- Ask "which layer is this and what must it survive?" rather than "what is the best tool?", and check the licence, since "open source" can mean source-available with limits.
- Vector storage rule of thumb: if you already run Postgres and have under about 50 million vectors, pgvector is enough.
- Sandboxing rule: one sandbox per task, destroyed after use, with no production credentials inside.
- For API versus open weights, data residency decides first, then cost and capability.
- Check any stack against eight capabilities: perception, reasoning, planning, tool execution, memory, guardrails, sandboxing and evaluation.
- Agents now need their own identities with scoped, short-lived tokens and policy as code; standing credentials are the most common serious mistake.
- Put policy in code, make verification its own step, track cost per outcome (per merged PR or resolved ticket) and trace every tool call.

## Links

- [650+ tools. 36 layers. One map.](https://aiengineeringinsider.substack.com/p/650-tools-36-layers-one-map-we-stopped) — The post itself has no outbound content links; it explains how to sort agent tools by layer, status and best-fit workload, gives short decision lists for frameworks, vector storage, sandboxes and API versus open weights, and lists the 2026 shifts and six recurring blueprints.

## Packages and tools

- [pgvector](https://github.com/pgvector/pgvector) — Postgres vector search extension; the post's default if you already run Postgres and stay under about 50 million vectors. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Relational database that, with pgvector, covers many agent vector-storage needs. · area: databases-orms
- [Qdrant](https://qdrant.tech) — Open-source vector database, named as the open default when pgvector is not enough. · area: databases-orms
- [Model Context Protocol](https://modelcontextprotocol.io) — Open protocol for giving agents tools and context; the post notes it is adding sampling and elicitation. · area: ai-llm

## Worth learning next

- pgvector scaling limits and indexing (HNSW) inside an existing Postgres deployment
- Short-lived, scoped credentials for agents and services on AWS and Kubernetes
- Running untrusted agent code in per-task sandboxed containers

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/650-tools-36-layers-one-map-we-stopped
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1724880c0c809c)
