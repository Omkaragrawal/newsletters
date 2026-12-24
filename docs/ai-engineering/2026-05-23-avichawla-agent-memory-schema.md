---
title: "Agent Memory Is Only as Good as Its Schema"
source: "Daily Dose of Data Science"
date: 2026-05-23
topic: ai-engineering
tags: [agent-memory, knowledge-graphs, pydantic, multi-hop-reasoning, temporal-data]
link: "https://blog.dailydoseofds.com/p/agent-memory-is-only-as-good-as-its"
gmail_thread: "19e51655d1e59fc5"
---

## Summary

Avi Chawla explains why knowledge-graph memory for agents goes wrong when the extraction LLM is left to invent its own structure: everything becomes a generic Topic or Object joined by RELATES_TO, and the graph is no more queryable than a vector store. Using Zep and its open-source Graphiti engine, the post shows how to define entity and edge types as Pydantic models, constrain which entity types each edge may connect, and let a five-step pipeline (entity extraction, entity resolution, fact extraction, fact resolution, temporal extraction) build a typed, bi-temporal graph. Context templates then turn selected typed facts into a prompt-ready block.

## Key takeaways

- Vector memory fails at multi-hop questions: "was Alice's project hit by Tuesday's outage?" needs the bridge fact "Project Atlas runs on PostgreSQL", which mentions neither Alice nor Tuesday, so similarity search misses it while graph traversal finds it.
- Define the ontology yourself: entity types (for example Project with status and type fields) and edge types (WORKS_ON with role, USES_TECHNOLOGY with proficiency) as Pydantic models, with docstrings and field descriptions that give concrete examples to guide extraction.
- Source/target constraints on edges act as guardrails: a relationship your schema doesn't allow is never stored, so the schema defines the space of valid memories, like typed function calling constrains tool arguments.
- Facts carry validity intervals (t_valid, t_invalid) and are invalidated rather than deleted when they change, so you can ask both "what is true now" and "what was true then".
- Zep caps schemas at 10 entity types, 10 edge types and 10 fields per type; start with 3-4 of each that cover most of the domain and grow from there.
- An untyped graph costs you graph construction without the benefit of structured filtering ("which active projects use PostgreSQL").

## Links

- [Graphiti](https://github.com/getzep/graphiti) — Zep's open-source temporal knowledge-graph engine used in the post for typed, bi-temporal agent memory. (not read: fetch limit)

## Packages and tools

- [Graphiti](https://github.com/getzep/graphiti) — Open-source engine for building temporal knowledge graphs as agent memory, with custom entity and edge types. · area: ai-llm
- [Zep](https://www.getzep.com/) — Agent memory platform with ontology definition (`EntityModel`, `EdgeModel`), entity resolution and context templates. · area: ai-llm
- [Pydantic](https://github.com/pydantic/pydantic) — Python data validation library used to declare memory entity and edge schemas. · area: data-validation

## Worth learning next

- Graph data modelling basics (nodes, typed edges, traversal queries) and when a graph beats a relational join
- Bi-temporal data modelling (event time vs ingestion time) for audit-friendly records
- Designing typed extraction schemas in TypeScript with Zod for a Node.js agent

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/agent-memory-is-only-as-good-as-its
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e51655d1e59fc5)
