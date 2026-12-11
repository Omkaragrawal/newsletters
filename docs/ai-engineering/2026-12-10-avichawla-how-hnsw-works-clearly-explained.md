---
title: "How HNSW Works, Clearly Explained"
source: "Daily Dose of Data Science"
date: 2026-12-10
topic: ai-engineering
tags: [vector-search, hnsw, rag, recall, quantization]
link: "https://blog.dailydoseofds.com/p/how-hnsw-works-clearly-explained"
---

## Summary

Explains how HNSW search walks a layered proximity graph from a sparse top layer down to layer 0, and then focuses on what changes in production: tuning recall against latency, memory budgeting, quantization, filtered search, deletions, rebuilds and sharding. The recurring message is to always measure HNSW against an exact-search baseline on real queries with realistic filters and load.

## Key takeaways

- Search starts at the top-layer entry point, greedily moves to closer neighbours, drops a layer when stuck, and explores a candidate list at layer 0.
- `k` is how many results you want; `ef_search` is the candidate list size (higher means better recall, more latency). Build-time knobs: `M` (links per node, costs memory) and `ef_construction` (build effort, costs insert time).
- Measure recall@k versus exact search at several `ef_search` values, together with p95/p99 latency under concurrent load.
- 1M x 768-dim float32 vectors is about 3.1 GB raw before graph links and metadata; int8 cuts vectors about 4x, binary about 32x, but re-measure recall including reranking (reranking cannot recover what never made the shortlist).
- Post-filtering can return fewer than k results; engines differ (Weaviate traverses through non-matching nodes, Qdrant adds filter-aware links, so create payload indexes before ingest). Benchmark recall within the filter.
- Soft deletes (e.g. hnswlib `mark_deleted`) do not reclaim memory and can degrade traversal; plan rebuilds (old and new index may coexist) and watch slow shards in scatter-gather queries. If exact scan meets SLOs, skip HNSW.

## Worth learning next

- pgvector HNSW tuning (`m`, `ef_construction`, `hnsw.ef_search`) and filtered queries in Postgres.
- DiskANN and IVF-PQ for indexes that do not fit in RAM.
