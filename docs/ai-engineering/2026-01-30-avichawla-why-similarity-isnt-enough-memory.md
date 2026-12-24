---
title: "Why Similarity Isn't Enough for Memory"
source: "Daily Dose of Data Science"
date: 2026-01-30
topic: ai-engineering
tags: [agent-memory, vector-databases, knowledge-graphs, embeddings]
link: "https://blog.dailydoseofds.com/p/why-similarity-isnt-enough-for-memory"
gmail_thread: "19c0b6c6fbf346fd"
---

## Summary

Explains why bolting a vector database onto an agent is not real memory. In the example, a user praises a steak restaurant in week 1, goes vegetarian in week 2 and asks for restaurant ideas in week 3; similarity search returns both food statements as equally relevant and the agent may suggest the steakhouse, because embeddings measure semantic closeness, not which fact is still true. The post lays out what agents need (short-term session context, and long-term semantic, episodic and procedural memory) and the pieces of a real memory system: fact extraction, conflict detection that marks facts as current or historical, and recency-weighted retrieval. It closes by showing Cognee, an open-source memory framework that combines vector, graph and relational stores.

## Key takeaways

- Similarity is not truth: a vector store can't tell that "went vegetarian" supersedes "loves steak", so retrieval needs a notion of which fact is current.
- Split memory into short-term (conversation, files, tool outputs for one session, lost at the token limit) and long-term (facts, preferences and experiences that persist across sessions).
- Long-term memory has three kinds: semantic (facts such as "works in fintech"), episodic (past events and solutions that worked) and procedural (system prompts and workflow instructions).
- A working memory layer needs conflict detection that archives superseded facts with a timestamp, plus retrieval biased toward recent memories.
- Cognee's approach uses three stores: vectors for semantic search, a graph for relationships and time, and a relational store for provenance and metadata; graph edges are weighted up when they contribute to good answers.

## Links

- [Cognee on GitHub](https://github.com/topoteretes/cognee) — Apache-2.0 "agent memory SDK" that turns documents, code and chat logs into graph-based long-term memory; the current README exposes remember, recall, forget and improve operations (the post shows the older add, cognify, memify and search calls) and supports stores such as Postgres and LanceDB.

## Packages and tools

- [cognee](https://github.com/topoteretes/cognee) — Open-source agent memory framework combining vector search, a knowledge graph and a relational store, with temporal conflict handling and usage-based graph weighting · area: ai-llm

## Worth learning next

- Designing a memory schema for an agent: fact extraction, validity timestamps and "superseded by" links, stored in Postgres with pgvector.
- Knowledge-graph retrieval (GraphRAG) versus plain vector RAG, and when the extra graph store is worth running.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-similarity-isnt-enough-for-memory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c0b6c6fbf346fd)
