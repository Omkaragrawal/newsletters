---
title: "How Pinterest Built a Production MCP Ecosystem"
source: "ByteByteGo"
date: 2026-05-11
topic: ai-engineering
tags: [mcp, ai-agents, authorization, case-study, platform-engineering]
link: "https://blog.bytebytego.com/p/how-pinterest-built-a-production"
gmail_thread: "19e17af46f9eaa77"
---

## Summary

A case study of how Pinterest connected its AI surfaces (internal chat, IDE plugins, chat bots, CLI agents) to internal systems such as Presto, Spark, Airflow and internal docs through the Model Context Protocol. MCP turns an N x M integration problem into N + M, but the protocol itself was the easy part. The real work was a central MCP registry, two layers of authorization, a unified deployment pipeline for many small servers, human approval for risky actions, and observability built into the server framework. By January the servers handled about 66,000 invocations a month for 844 monthly users, saving an estimated 7,000 hours a month.

## Key takeaways

- MCP only standardises discovery and invocation; auth, deployment, service discovery and governance are yours to build, and that is where most of the effort goes.
- Prefer many small, domain-specific MCP servers over one big one: each gets its own access policy, and fewer tool descriptions means less context-window waste.
- Many small servers only work with a paved-path deployment pipeline; otherwise the per-server boilerplate kills adoption.
- Use defence in depth for agent tools: coarse JWT and namespace checks at the Envoy proxy, then per-tool authorization decorators and business-group gating inside each server.
- Inside a fully owned environment you can reuse the user's existing session instead of the spec's per-server OAuth flow; third-party servers still need per-server OAuth.
- A registry (web UI plus API) is the governance backbone: only registered servers count as approved for production, and clients use it to check per-user access.
- Require human-in-the-loop approval and MCP elicitation for sensitive or destructive actions, since automated actions have a bigger blast radius.
- Measure impact with "minutes saved per invocation" estimates times invocation counts as a single north-star number.

## Links

- [Building an MCP Ecosystem at Pinterest](https://medium.com/pinterest-engineering/building-an-mcp-ecosystem-at-pinterest-d881eb4c16f1) — Pinterest Engineering's original post on its cloud-hosted MCP servers, registry, layered auth and usage numbers. (not read: fetch limit)
- [Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) — Anthropic's announcement of MCP as an open standard for connecting models to tools and data sources. (not read: fetch limit)

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open client-server protocol for LLM tool discovery and invocation. · area: ai-llm
- [Envoy](https://github.com/envoyproxy/envoy) — Edge and service proxy used here to validate JWTs and enforce coarse access policies. · area: http-networking
- [SPIFFE](https://github.com/spiffe/spiffe) — Workload identity standard used for service-to-service MCP calls without a human user. · area: security
- [Presto](https://github.com/prestodb/presto) — Distributed SQL query engine behind Pinterest's busiest MCP server. · area: databases-orms
- [Apache Spark](https://github.com/apache/spark) — Batch processing engine whose job debugging is exposed via an MCP server. · area: devops-infra
- [Apache Airflow](https://github.com/apache/airflow) — Workflow orchestrator; Spark MCP tools are scoped to its support channels. · area: devops-infra
- [WorkOS Pipes](https://workos.com/) — Sponsor: managed OAuth connectors for agents to call third-party APIs. · area: security

## Worth learning next

- MCP authorization spec (OAuth 2.1 flow) and when to replace it with an internal identity proxy.
- Designing an internal tool registry with per-user authorization checks for agents.
- JWT validation and header propagation at an Envoy edge for Node.js services.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-pinterest-built-a-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e17af46f9eaa77)
