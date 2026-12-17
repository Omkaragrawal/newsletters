---
title: "Classic RAG vs GraphRAG vs Agentic RAG: A Complete Guide for Backend Engineers"
source: "System Design Nuggets"
date: 2026-12-12
topic: ai-engineering
tags: [rag, graph-rag, agentic-rag, hybrid-search, reranking]
link: "https://designgurus.substack.com/p/classic-rag-vs-graphrag-vs-agentic"
gmail_thread: "1a26b2207cbb1ff9"
---

## Summary

A long guide (paywalled after the classic RAG section) comparing three ways to ground an LLM. Its main idea: GraphRAG changes the index (entities, relationships and community summaries) while agentic RAG changes the control flow (an agent plans, calls, checks and repeats retrieval), so the two are independent and can be combined. The free part covers the shared RAG pattern and classic RAG's components in depth.

## Key takeaways

- Diagnose which axis a question lives on: answers that need relationships across documents are an indexing problem (GraphRAG); answers that need several lookups, a plan or a check are a control-flow problem (agentic RAG). An agent on a poor index just makes wrong answers more expensive.
- Ingestion and query must use the same embedding model; vectors from different models live in incompatible spaces.
- Chunking decides what can be found: attach document title and section heading to each chunk and keep neighbours available for expansion, which often helps more than a better embedding model.
- Filter by permissions before results reach the model; in multi-user systems this is a security requirement, not an optimisation.
- Hybrid search (dense vectors plus BM25 for exact terms like product codes and error messages) and reranking a generous candidate set (about 50 down to 5) are standard quality wins, at some latency cost.
- Classic RAG fits single-passage answers with predictable cost and latency, but fails on multi-hop questions where the connecting chunk doesn't resemble the question.

## Links

- [Designing AI systems for hallucinations, safety and reliability](https://designgurus.substack.com/p/designing-for-ai-failures-hallucinations) — Earlier guide on grounding, confidence scoring, verification layers and human review. (not read: from issue text)
- [System design for AI: how transformers and vector databases work](https://designgurus.substack.com/p/system-design-for-ai-how-transformers) — Primer on embeddings, similarity search and vector databases. (not read: from issue text)

## Worth learning next

- Build hybrid retrieval in Postgres (pgvector plus full-text search) with reciprocal rank fusion and a reranker, for a Node.js service.
- Try a small GraphRAG index (entities and relations extracted by an LLM) on documents where multi-hop questions fail.

## Source

- Issue on the web: https://designgurus.substack.com/p/classic-rag-vs-graphrag-vs-agentic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26b2207cbb1ff9)
