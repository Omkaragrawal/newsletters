---
title: "How CockroachDB Built Vector Indexing at Scale"
source: "ByteByteGo"
date: 2026-05-25
topic: databases
tags: [cockroachdb, vector-search, distributed-sql, quantization, multi-tenancy]
link: "https://blog.bytebytego.com/p/how-cockroachdb-built-vector-indexing"
gmail_thread: "19e5fc5c227365ba"
---

## Summary

ByteByteGo explains how Cockroach Labs added vector search to CockroachDB with a new index called C-SPANN. The team wrote six requirements (no central coordinator, no large in-memory structures, few network hops, sharding-compatible layout, no hot spots, real-time incremental updates) and found that HNSW, classic IVF and separate vector databases each broke at least one. C-SPANN is a wide, shallow hierarchical K-means tree whose partitions are stored as ordinary key-value rows in CockroachDB ranges, so splitting, rebalancing, caching, replication and multi-region placement come for free. It combines ideas from Microsoft's SPANN and SPFresh papers and Google's ScaNN.

## Key takeaways

- Store the index as regular table data: because partitions live in CockroachDB ranges, the existing machinery splits, rebalances and caches them, and a restarted node serves queries immediately with no warm-up.
- A K-means tree with fanout of about 100 needs only 3 levels for 1 million vectors and 5 for 10 billion; each level's partitions can be searched in parallel and leaves scan a few hundred candidates with SIMD.
- Background split (balanced K-means into two) and merge keep partitions sized, and SPFresh-style nearest-partition reassignment after a split keeps recall high without full rebuilds.
- RaBitQ quantization cuts a 1,536-dim embedding from about 3 KB to about 200 bytes (94% smaller); results are then reranked using full-precision vectors for the candidate set, the classic "cheap approximate filter, exact refine" pattern.
- Prefix columns (`VECTOR INDEX (user_id, embedding)`) build a separate tree per tenant, so search cost scales with one user's vectors, isolates tenants, and combined with `REGIONAL BY ROW` keeps data and index in the user's region.
- Limits in the 25.2 preview: Euclidean distance only (cosine and inner product planned), limited filtering on non-prefix columns, and it loses raw-latency benchmarks to in-memory vector databases; it fits transactional, multi-tenant, multi-region workloads best.

## Links

- [Real-time indexing for billions of vectors in CockroachDB](https://www.cockroachlabs.com/blog/cspann-real-time-indexing-billions-vectors/) — Cockroach Labs' engineering post on C-SPANN, the source for this article. (not read: fetch limit)

## Packages and tools

- [CockroachDB](https://www.cockroachlabs.com/) — Distributed SQL database; 25.2 previews the C-SPANN vector index with pgvector-compatible syntax. · area: databases-orms
- [pgvector](https://github.com/pgvector/pgvector) — Postgres vector extension built on HNSW, cited as the in-memory graph approach that resists sharding. · area: databases-orms
- [Weaviate](https://weaviate.io/) — Vector database that uses HNSW. · area: databases-orms
- [Pinecone](https://www.pinecone.io/) — Managed standalone vector database, the "separate system" alternative. · area: databases-orms
- [ScaNN](https://github.com/google-research/google-research/tree/master/scann) — Google's vector search library whose quantization ideas C-SPANN borrows. · area: ai-llm

## Worth learning next

- Compare HNSW (graph, in-memory) with IVF and SPANN-style partitioned indexes on update cost, memory and sharding.
- Look at how pgvector's HNSW and IVFFlat behave for a multi-tenant RAG table, and when a tenant-prefixed index would help.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-cockroachdb-built-vector-indexing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5fc5c227365ba)
