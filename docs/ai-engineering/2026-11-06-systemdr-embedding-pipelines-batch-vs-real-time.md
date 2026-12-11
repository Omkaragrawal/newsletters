---
title: "Embedding Generation Pipelines — Batch vs. Real-Time Strategies"
source: "System Design Roadmap"
date: 2026-11-06
topic: ai-engineering
tags: [embeddings, batching, rag, inference, caching]
link: "https://systemdr.systemdrd.com/p/embedding-generation-pipelines-batch"
---

## Summary

Explains the first design decision for any embedding pipeline: does the workload tolerate delay (batch) or sit in a request path that needs a vector in milliseconds (real-time)? A marketplace that re-embedded 4.2M SKUs through a real-time query API took 11 days and about $3,800; a proper batch pipeline did it in 6 hours for $140 on the same model and GPUs. It covers GPU dynamic batching, micro-batching windows for real-time paths, the common hybrid of pre-computed plus real-time, and the failure modes that are specific to each path. The email ends partway through; the rest is on the web.

## Key takeaways

- Batching is cheap because small-input encoder inference is bound by kernel launch overhead and memory bandwidth; going from batch 32 to 64 on an A10G adds under 15% latency while doubling throughput, until memory or padding waste limits it.
- Real-time paths use micro-batching with a 5-10 ms collection window; too short never batches, too long breaks the p99 SLA.
- Most production RAG is hybrid: batch-embed everything predictable (catalogue, documents) and keep real-time only for user queries.
- Batch throughput scales with GPUs until I/O (reading sources, writing vectors) becomes the bottleneck, typically at 4-8 GPUs per node.
- Embedding drift: changing or fine-tuning the model puts old and new vectors in different spaces, silently degrading relevance; re-embed everything and version vectors with the model.
- Cache embeddings for the most frequent queries (power-law traffic: ~5% of unique queries can be 40%+ of volume).
- Failure handling differs: batch failure is a freshness problem (alert and rerun idempotently); real-time failure is an availability problem (circuit breaker, keyword-search or cached fallback). Pin tokenizer and truncation config identically across both paths.

## Worth learning next

- Building a Kafka-driven batch embedding backfill with idempotent writes to pgvector.
- Micro-batching requests in a Node.js inference gateway with a time/size window.
