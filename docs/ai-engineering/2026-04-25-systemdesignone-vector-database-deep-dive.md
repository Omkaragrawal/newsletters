---
title: "Vector Database - A Deep Dive"
source: "The System Design Newsletter"
date: 2026-04-25
topic: ai-engineering
tags: [vector-search, hnsw, embeddings, pgvector, quantization]
link: "https://newsletter.systemdesign.one/p/what-is-a-vector-database"
gmail_thread: "19dc3e99d0d14689"
---

## Summary

A guest post (by a cloud infrastructure engineer) explaining vector databases from the ground up for backend engineers. It shows why relational indexes fail for semantic search (there is no exact value to look up, so naive similarity search is an O(n) scan over every embedding), then walks through the storage layer (quantization, memory vs disk tiers, durability) and the HNSW index as a multi-layer "zoom level" graph. The free email ends partway through; the query layer (ANN search, pre vs post metadata filtering, ranking), production operations and the pgvector-vs-dedicated decision framework are for paid members.

## Key takeaways

- Brute-force similarity is O(n): at 0.1 ms per distance, 10,000 chunks is about 1 s per query, 10 million chunks about 16 minutes, so an ANN index is mandatory at scale.
- One 1,536-dimension float32 embedding is about 6 KB; scalar (int8) or binary quantization cuts storage and memory 4x or more at a small recall cost.
- HNSW has two main knobs: M (links per node) and ef (neighbours explored per search); higher values raise recall but slow queries and grow the index.
- HNSW builds are expensive (each insert computes distances and rewires the graph), so bulk-build offline and plan for index rebuild time in recovery.
- pgvector is enough below roughly 100,000 vectors with moderate QPS and keeps the stack simple; move to dedicated infrastructure when data reaches millions and latency targets tighten.
- Ask how your vector store handles a node crash mid-write, sync vs async persistence and restart rebuild time before production.

## Links

- [pgvector](https://github.com/pgvector/pgvector) — PostgreSQL extension that adds a vector type, distance operators and HNSW/IVFFlat indexes. (not read: fetch limit)

## Packages and tools

- [pgvector](https://github.com/pgvector/pgvector) — Vector similarity search inside Postgres. · area: databases-orms
- [OpenAI text-embedding-3-small](https://platform.openai.com/docs/guides/embeddings) — 1,536-dimension embedding model used in the example. · area: ai-llm
- [Unblocked](https://getunblocked.com/) — Context engine for coding agents (sponsor webinar). · area: ai-llm

## Worth learning next

- Build a small pgvector index in Postgres from Node.js and measure recall and latency while varying HNSW `m` and `ef_search`.
- Study pre-filtering vs post-filtering with metadata in ANN search and how each affects recall.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/what-is-a-vector-database
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dc3e99d0d14689)
