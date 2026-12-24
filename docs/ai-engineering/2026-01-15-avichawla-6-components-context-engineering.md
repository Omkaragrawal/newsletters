---
title: "6 Components of Context Engineering"
source: "Daily Dose of Data Science"
date: 2026-01-15
topic: ai-engineering
tags: [context-engineering, rag, agent-memory, mcp, prompting, retrieval]
link: "https://blog.dailydoseofds.com/p/6-components-of-context-engineering"
gmail_thread: "19bbe8101c04efda"
---

## Summary

The issue argues that an AI app's output quality depends far more on the information pipeline around the model than on the model or prompt, and splits "context engineering" into six parts: prompting techniques, query augmentation, long-term memory, short-term memory, knowledge-base retrieval, and tools and agents. For each it lists the main techniques and common mistakes, and points to open-source tools for memory (Cognee) and multi-source retrieval (Airweave). It ends with MCP turning N×M model-tool integrations into N+M.

## Key takeaways

- Rough split of what drives output quality: model choice about 15%, prompt about 10%, everything else (retrieval, memory, tools, query handling) about 75%.
- Query augmentation fixes vague user questions before retrieval: rewriting, expansion with synonyms, decomposition into sub-questions, or a query agent that reformulates based on first results.
- Long-term memory can be vector (semantic search over past interactions) or graph based, and holds episodic (events), semantic (facts about the user) and procedural (how they like things done) memory.
- Short-term memory mistakes: stuffing too much history, leaving out critical context, burying key context at the end, and no summarisation for long chats.
- Treat retrieval as three layers: pre-retrieval (chunking, metadata, tables, sync), retrieval (embedding model, vector vs hybrid with BM25, re-ranking) and augmentation (formatting, citations, contradictions); fixing chunking or sync often beats changing models.
- MCP reduces integrations from N×M (models times tools) to N+M through one protocol layer.

## Links

- [Cognee](https://github.com/topoteretes/cognee) — Open-source memory SDK that turns documents, code and conversations into a self-hosted knowledge graph, with remember, recall, forget and improve operations.
- [Airweave](https://github.com/airweave-ai/airweave) — Open-source context retrieval layer that syncs and indexes 50+ apps and databases and exposes one search interface via SDKs, REST, MCP or framework integrations.
- [Model Context Protocol crash course, part 1](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Introduces MCP as a standard way to connect AI systems to tools and data and walks through the limits of earlier approaches (context stuffing, RAG, prompt chaining, early function calling); the rest is paywalled (not read: paywall).

## Packages and tools

- [Cognee](https://github.com/topoteretes/cognee) — Knowledge-graph memory layer for AI agents · area: ai-llm
- [Airweave](https://github.com/airweave-ai/airweave) — Sync-and-search context layer over SaaS apps and databases for agents · area: ai-llm

## Worth learning next

- Hybrid search (BM25 plus vectors) with re-ranking in Postgres (pgvector plus full-text) for a Node.js RAG service.
- Designing agent memory types (episodic, semantic, procedural) and when to summarise conversation history.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/6-components-of-context-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bbe8101c04efda)
