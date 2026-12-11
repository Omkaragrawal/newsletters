---
title: "650+ tools. 36 layers. One map. We stopped guessing which AI agent tool to use. Here's how."
source: "AI Engineering Insider"
date: 2026-10-25
topic: ai-engineering
tags: [ai-agents, pgvector, sandboxing, mcp, architecture-decisions]
link: "https://aiengineeringinsider.substack.com/p/650-tools-36-layers-one-map-we-stopped"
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

## Worth learning next

- pgvector scaling limits and indexing (HNSW) inside an existing Postgres deployment
- Short-lived, scoped credentials for agents and services on AWS and Kubernetes
- Running untrusted agent code in per-task sandboxed containers
