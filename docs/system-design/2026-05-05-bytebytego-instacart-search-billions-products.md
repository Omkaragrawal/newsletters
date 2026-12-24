---
title: "How Instacart Built a Search for Billions of Products"
source: "ByteByteGo"
date: 2026-05-05
topic: system-design
tags: [postgres, pgvector, hybrid-search, elasticsearch, case-study]
link: "https://blog.bytebytego.com/p/how-instacart-built-a-search-for"
gmail_thread: "19df8c84c8f9ebce"
---

## Summary

ByteByteGo retells how Instacart's search moved through four architectures: Elasticsearch, then Postgres full-text search, then Postgres plus a separate FAISS semantic service, and finally everything in Postgres with pgvector. The driver was an unusual write-heavy workload: billions of daily writes for prices, stock, discounts and ML features across a catalog of billions of items, all of which must show up in results within seconds. Consolidating search, vectors and availability into one database cut writes, made search about twice as fast and reduced zero-result searches.

## Key takeaways

- Elasticsearch wants denormalized documents, so one price change rewrites and reindexes the whole document; with billions of writes a day that crushed indexing and made data fixes take days. Moving to a normalized Postgres model (GIN indexes, `ts_rank`) cut write load about 10x because a price change only touches the price table.
- Running keyword (Postgres) and semantic (FAISS) retrieval as two services worked, but FAISS couldn't filter on attributes at retrieval time, so they overfetched and post-filtered, dropping relevant items, and paid for keeping two systems in sync.
- pgvector put vectors next to inventory, so in-stock filtering runs before the ANN search instead of after; an A/B test showed 6% fewer zero-result searches. Hundreds of per-retailer FAISS indexes became a few hybrid indexes grouped by retailer traits.
- "Bring the compute to the data": one query that matches, joins availability and filters inside the database replaced several network round trips and in-app joins, roughly halving latency with the same algorithms and hardware.
- Limits: pgvector is comfortable up to about 50-100 million vectors per index (Instacart stays under it by partitioning per retailer); consolidation creates noisy-neighbour risk; a greenfield, read-heavy team may rightly pick a managed vector DB.
- Per-retailer index parameter tuning gave little benefit, a reminder to measure before optimising.
- Elasticsearch is still the right fit for read-heavy, append-only workloads like log analytics; the problem was the mismatch with Instacart's write pattern.

## Links

- [How Instacart Built a Modern Search Infrastructure on Postgres](https://company.instacart.com/tech-innovation/how-instacart-built-a-modern-search-infrastructure-on-postgres) — Instacart's own engineering write-up of the move from Elasticsearch to Postgres and then pgvector, the source for this article. (not read: fetch limit)
- [What is Elasticsearch](https://www.elastic.co/what-is/elasticsearch) — Elastic's overview of Elasticsearch as a distributed search and analytics engine. (not read: fetch limit)

## Packages and tools

- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension for storing vectors and running approximate nearest neighbour search alongside relational data. · area: databases-orms
- [FAISS](https://github.com/facebookresearch/faiss) — Meta's vector similarity search library, Instacart's earlier semantic retrieval service. · area: ai-llm
- [Elasticsearch](https://www.elastic.co/elasticsearch) — Full-text search engine using BM25; replaced at Instacart because of document-rewrite costs. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Relational database with built-in full-text search (GIN indexes, ts_rank). · area: databases-orms
- [Pinecone](https://www.pinecone.io) — Managed vector database, the alternative path for greenfield teams. · area: databases-orms

## Worth learning next

- Hybrid search in Postgres: combine `tsvector` keyword ranking with pgvector similarity (for example reciprocal rank fusion) in one query.
- Pre-filtering versus post-filtering in ANN search, and how HNSW/IVFFlat indexes behave with selective filters.
- When denormalized search documents (Elasticsearch, OpenSearch) fit and when write amplification makes them the wrong choice.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-instacart-built-a-search-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df8c84c8f9ebce)
