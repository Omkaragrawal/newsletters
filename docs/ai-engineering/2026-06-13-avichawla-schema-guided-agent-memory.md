---
title: "Schema Guided Agent Memory for Production Agents"
source: "Daily Dose of Data Science"
date: 2026-06-13
topic: ai-engineering
tags: [agent-memory, knowledge-graphs, pydantic, reasoning-models]
link: "https://blog.dailydoseofds.com/p/schema-guided-agent-memory-for-production"
gmail_thread: "19ebddeb2357139d"
---

## Summary

The issue argues that agent memory fails less on recall than on structure: when an LLM extracts entities and relationships from raw text with no guidance, types collapse into generic labels and edges flatten into a single "RELATES_TO", so the knowledge graph behaves like a costly vector store. The fix is to constrain extraction with a schema: typed Pydantic entity models, edge types with allowed source and target types, and temporal fact resolution that invalidates outdated edges while keeping history. Zep's open-source Graphiti library is presented as an implementation. A sponsored opener covers Kimi K2.7 Code, which beats K2.6 on coding benchmarks with 30% fewer thinking tokens.

## Key takeaways

- Constrain the output space before generation: define entity types as Pydantic models with typed fields and descriptive docstrings, and edge types with source/target constraints, so the graph can only form valid, queryable relationships.
- Keep the schema small: at most about 10 entity types, 10 edge types and 10 fields per type; start with 3-4 of each and add more only when retrieval fails.
- Memory needs time: resolve facts so outdated edges are invalidated (with history kept) and the agent never silently serves stale state.
- The hard question in agent memory is what never to store; a schema doubles as the list of what the agent is allowed to remember.
- More thinking is not always better for coding: Kimi K2.7 Code reports +21.8% on Kimi Code Bench v2, +11.0% on Program Bench and +31.5% on MLS Bench Lite over K2.6 while using 30% fewer thinking tokens, by matching reasoning depth to task difficulty.

## Links

- [Graphiti](https://github.com/getzep/graphiti) — Zep's open-source temporal knowledge-graph library with Pydantic ontologies, schema-guided extraction, entity and fact resolution and temporal windowing. (not read: fetch limit)
- Kimi K2.7 Code on Hugging Face, the in-depth agent memory article with code, and the back-catalogue crash courses (MCP, agentic systems, RAG, quantization, conformal prediction, causal inference, federated learning, model compression and others) came only as tracking redirects. (not read: fetch limit)

## Packages and tools

- [Graphiti](https://github.com/getzep/graphiti) — Temporal knowledge-graph library for agent memory with schema-guided extraction · area: ai-llm
- [Pydantic](https://github.com/pydantic/pydantic) — Python data validation; used to define entity and edge schemas for extraction · area: data-validation

## Worth learning next

- Designing a typed memory schema (with Zod or Pydantic) for a domain agent before adding more retrieval
- Bi-temporal data modelling: valid time vs recorded time for facts that change

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/schema-guided-agent-memory-for-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ebddeb2357139d)
