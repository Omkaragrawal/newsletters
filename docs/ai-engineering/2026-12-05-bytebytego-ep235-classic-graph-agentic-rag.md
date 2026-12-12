---
title: "EP235: Classic RAG, GraphRAG & Agentic RAG"
source: "ByteByteGo"
date: 2026-12-05
topic: ai-engineering
tags: [rag, agents, agent-memory, jwt, microservices]
link: "https://blog.bytebytego.com/p/ep235-classic-rag-graphrag-and-agentic"
gmail_thread: "1a2470e159e333d6"
---

## Summary

A weekly system design refresher with five short explainers: three RAG styles, monolith vs microservices, the agentic AI loop, cookies vs sessions vs JWT vs PASETO, and short-term vs long-term memory in AI agents.

## Key takeaways

- Classic RAG: chunk, embed, store in a vector index, retrieve once and stuff into the prompt. GraphRAG: store entities and relationships in a graph and retrieve nodes or subgraphs as context. Agentic RAG: an agent picks tools, retrieves, checks sufficiency and repeats with refined searches.
- Monoliths are simple to build but every change redeploys everything; microservices deploy independently with a database per service and an API gateway in front.
- Agentic loop: goal, gather context, plan, act via tools, collect results, evaluate, update plan, finish, and escalate to a human on missing permissions or approvals.
- Sessions keep state server-side keyed by a cookie session ID; JWTs carry signed claims the server verifies statelessly; PASETO is a stricter token format with versioned, fixed algorithms that avoids JWT algorithm-confusion bugs.
- Agent memory: the context window is short-term and resets each call; long-term memory (episodic, semantic, procedural) lives in external storage and is retrieved into the window, then written back after sessions.

## Links

- [EP235: Classic RAG, GraphRAG & Agentic RAG](https://blog.bytebytego.com/p/ep235-classic-rag-graphrag-and-agentic) — The issue itself; it has no outbound reference links apart from sponsor slots. Its five short explainers compare classic, graph-based and agentic retrieval, contrast monoliths with microservices behind an API gateway, lay out the agentic AI goal-plan-act-evaluate loop, explain cookies, server sessions, JWT and PASETO, and separate an agent's context-window memory from long-term external memory.

## Packages and tools

- [JWT](https://jwt.io) — Signed token format carrying claims such as user ID and expiry, verified by the server without a session store. · area: security
- [PASETO](https://paseto.io) — Stricter alternative to JWT with versioned protocols and fixed algorithms, which avoids algorithm-confusion mistakes. · area: security

## Worth learning next

- When GraphRAG is worth its extra ingestion cost compared with hybrid vector + keyword search.
- Designing a long-term memory store for an agent on Postgres/pgvector from a Node.js service.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep235-classic-rag-graphrag-and-agentic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2470e159e333d6)
