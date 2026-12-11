---
title: "How Embeddings Actually Work"
source: "The Coding Gopher"
date: 2026-11-30
topic: ai-engineering
tags: [embeddings, vector-search, pgvector, rag, postgres]
link: "https://thecodinggopher.substack.com/p/how-embeddings-actually-work"
---

## Summary

A practical explainer of text embeddings: what the fixed-length vectors are, how contrastive training places similar meanings close together, how cosine similarity compares them, and how to build semantic search and RAG on Postgres with pgvector. It ends with the production issues that usually bite (storage, re-embedding, exact-match weakness, chunking).

## Key takeaways

- Output size is fixed per model (e.g. 1,536 for text-embedding-3-small, 3,072 for -large, 384 for all-MiniLM-L6-v2), whatever the input length.
- Sentence embedding models are transformers trained contrastively on matching pairs and pool token outputs into one vector; that is different from an LLM's per-token input embeddings.
- For unit-normalised vectors cosine similarity equals the dot product, which keeps search cheap.
- Exact search is O(N); beyond a few hundred thousand vectors use an ANN index such as HNSW. pgvector supports `CREATE INDEX ... USING hnsw (embedding vector_cosine_ops)` and the `<=>` cosine-distance operator.
- 1M chunks x 1,536 floats x 4 bytes is about 6 GB before the index; the `dimensions` parameter can shrink vectors at a small quality cost.
- Store the model name with each vector (changing models means re-embedding everything), and use hybrid search with BM25 for IDs, error codes and exact phrases.

## Worth learning next

- pgvector HNSW tuning (`m`, `ef_construction`, `ef_search`) and hybrid search in Postgres with full-text search plus reciprocal rank fusion.
- Chunking strategies (overlap, keeping headings with content) and how to evaluate retrieval quality.
