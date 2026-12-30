---
title: "Design a Semantic Search System with Vector DBs — Walkthrough"
source: "systemdr"
date: 2026-12-29
topic: ai-engineering
tags: [vector-search, embeddings, hybrid-search, reranking, chunking, system-design-interview]
link: "https://systemdr.systemdrd.com/p/design-a-semantic-search-system-with"
gmail_thread: "1a2bfda3329bdcfb"
---

## Summary

A system-design interview walkthrough (search and ranking archetype) for meaning-based search: why keyword search (BM25, TF-IDF) misses paraphrases, how an ingestion pipeline chunks and embeds documents into a vector database, and how the query path combines approximate nearest-neighbour search, cross-encoder re-ranking and hybrid keyword-plus-vector ranking. The email covers the first two steps; the rest of the walkthrough is behind the paywall.

## Key takeaways

- Two-stage retrieval is the core shape: a fast ANN search (usually HNSW, roughly O(log N) per query) pulls the top ~50 chunks by cosine or dot-product similarity, then a slower but more precise cross-encoder re-scores those 50 and returns the final top 10.
- Hybrid search covers each method's blind spot: vector search misses exact keyword matches (IDs, names, codes), BM25 misses synonyms and paraphrases; merge the two ranked lists with Reciprocal Rank Fusion.
- Chunk before embedding because models have token limits: about 512-token chunks with ~50-token overlap, each with its own embedding and a pointer back to the parent document so matches resolve to documents.
- Use the same embedding model for queries and documents; a typical setup yields 1536-dimensional vectors stored in Pinecone, Weaviate, pgvector or Qdrant.

## Links

- [Design a Semantic Search System with Vector DBs — Walkthrough](https://systemdr.systemdrd.com/p/design-a-semantic-search-system-with) — The full walkthrough; the email covers the embedding and search pipelines only. (not read: from issue text)

## Packages and tools

- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension for storing vectors and running similarity search. · area: databases-orms
- [Pinecone](https://www.pinecone.io/) — Managed vector database. · area: databases-orms
- [Weaviate](https://weaviate.io/) — Open-source vector database with built-in hybrid search. · area: databases-orms
- [Qdrant](https://qdrant.tech/) — Open-source vector database. · area: databases-orms
- [OpenAI text-embedding-3](https://platform.openai.com/docs/guides/embeddings) — Hosted embedding models named for the ingestion pipeline. · area: ai-llm
- [Cohere Embed](https://cohere.com/embed) — Hosted embedding models, the other named option. · area: ai-llm

## Worth learning next

- Building hybrid search in Postgres with pgvector plus full-text search and RRF in SQL, from a Node.js service.
- HNSW parameters (M, ef_construction, ef_search) and their recall vs latency trade-off.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-a-semantic-search-system-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bfda3329bdcfb)
