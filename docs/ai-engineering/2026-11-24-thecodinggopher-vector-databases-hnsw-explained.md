---
title: "How Vector Databases Actually Work: HNSW Explained"
source: "The Coding Gopher"
date: 2026-11-24
topic: ai-engineering
tags: [vector-search, hnsw, pgvector, embeddings, rag]
link: "https://thecodinggopher.substack.com/p/vector-databases-hnsw-explained"
---

## Summary

Explains how vector databases answer k-nearest-neighbour queries over embeddings, why exact search stops scaling past tens of thousands of vectors, and how the HNSW (Hierarchical Navigable Small World) graph gives millisecond, high-recall approximate search. It closes with the pgvector tuning knobs and the operational problems that show up in production.

## Key takeaways

- Pick the distance metric the embedding model was trained for; on normalised vectors cosine and dot product give the same ranking (pgvector operators `<=>`, `<#>`, `<->`).
- Exact search is O(N) per query: 1M x 1,536-dim vectors is about 1.5B multiply-adds and ~6 GB scanned per query. Below ~100K vectors, skip the index.
- HNSW works like a skip list over a graph: sparse upper layers give long jumps, layer 0 runs a beam search of width `ef_search`; hops grow roughly with log N.
- Tune `m` and `ef_construction` at build time, then raise `hnsw.ef_search` (no rebuild needed) until recall measured against exact search on real queries is good enough.
- Production pain: RAM (10M x 1,536 float32 is ~61 GB before the graph; use halfvec or quantisation plus re-ranking), long build times, filtered queries returning fewer than k rows (pgvector 0.8 iterative scans), and delete tombstones that need periodic reindexing.
- Already on Postgres: pgvector + HNSW handles millions of vectors; hundreds of millions with heavy filtering or multi-tenancy points to a dedicated vector DB, DiskANN or IVF.

## Worth learning next

- pgvector in a Node.js service: HNSW index creation, `ef_search` tuning and a recall test harness.
- Quantisation (halfvec, binary, PQ) with re-ranking for RAG retrieval cost control.
