---
title: "EP235: Classic RAG, GraphRAG & Agentic RAG"
source: "ByteByteGo"
date: 2026-12-05
topic: ai-engineering
tags: [rag, agents, agent-memory, jwt, microservices]
link: "https://blog.bytebytego.com/p/ep235-classic-rag-graphrag-and-agentic"
---

## Summary

A weekly system design refresher with five short explainers: three RAG styles, monolith vs microservices, the agentic AI loop, cookies vs sessions vs JWT vs PASETO, and short-term vs long-term memory in AI agents.

## Key takeaways

- Classic RAG: chunk, embed, store in a vector index, retrieve once and stuff into the prompt. GraphRAG: store entities and relationships in a graph and retrieve nodes or subgraphs as context. Agentic RAG: an agent picks tools, retrieves, checks sufficiency and repeats with refined searches.
- Monoliths are simple to build but every change redeploys everything; microservices deploy independently with a database per service and an API gateway in front.
- Agentic loop: goal, gather context, plan, act via tools, collect results, evaluate, update plan, finish, and escalate to a human on missing permissions or approvals.
- Sessions keep state server-side keyed by a cookie session ID; JWTs carry signed claims the server verifies statelessly; PASETO is a stricter token format with versioned, fixed algorithms that avoids JWT algorithm-confusion bugs.
- Agent memory: the context window is short-term and resets each call; long-term memory (episodic, semantic, procedural) lives in external storage and is retrieved into the window, then written back after sessions.

## Worth learning next

- When GraphRAG is worth its extra ingestion cost compared with hybrid vector + keyword search.
- Designing a long-term memory store for an agent on Postgres/pgvector from a Node.js service.
