---
title: "How HNSW Works, Clearly Explained"
source: "Daily Dose of Data Science"
date: 2026-12-10
topic: ai-engineering
tags: [vector-search, hnsw, rag, recall, quantization]
link: "https://blog.dailydoseofds.com/p/how-hnsw-works-clearly-explained"
gmail_thread: "1a25d34286324edd"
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

## Links

- [How HNSW Works, Clearly Explained](https://blog.dailydoseofds.com/p/how-hnsw-works-clearly-explained) — The issue itself: describes the layered HNSW search and then the production concerns of recall vs latency tuning, memory budgets, quantization, filtered search, deletions, rebuilds and sharding, always measured against an exact-search baseline. It links out only to the sponsor and to the author's own RAG course, so no other links are listed.

## Packages and tools

- [hnswlib](https://github.com/nmslib/hnswlib) — Header-only C++/Python HNSW library; the issue uses its `mark_deleted` soft delete to show that deleting and reclaiming memory are separate steps. · area: databases-orms
- [Weaviate](https://weaviate.io/) — Vector database that, for filtered search, can traverse through nodes outside the filter allow-list while only admitting eligible nodes to results. · area: databases-orms
- [Qdrant](https://qdrant.tech/) — Vector database that adds filter-aware graph links for indexed payload fields, so payload indexes should be created before ingest. · area: databases-orms
- [DiskANN](https://github.com/microsoft/DiskANN) — Approximate nearest neighbour index designed to search an SSD-resident graph when the working set does not fit in RAM. · area: databases-orms
- [QVAC](https://github.com/tetherto/qvac) — Sponsored item: open-source SDK from Tether that puts local LLM, speech and vision engines behind one JavaScript API on mobile and desktop, with resumable model downloads and a llama.cpp fork (Fabric) for on-device LoRA fine-tuning. · area: ai-llm

## Worth learning next

- pgvector HNSW tuning (`m`, `ef_construction`, `hnsw.ef_search`) and filtered queries in Postgres.
- DiskANN and IVF-PQ for indexes that do not fit in RAM.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-hnsw-works-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25d34286324edd)
