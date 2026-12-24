---
title: "How Airtable Built the Search Layer Behind Their AI Features"
source: "ByteByteGo"
date: 2026-05-27
topic: system-design
tags: [vector-search, multi-tenancy, hnsw, milvus, case-study, partitioning]
link: "https://blog.bytebytego.com/p/how-airtable-built-the-search-layer"
gmail_thread: "19e6a146e95ebd40"
---

## Summary

A case study of the self-hosted vector search layer behind Airtable's Omni assistant and linked-record recommendations. The thread running through it is one property of the data: millions of small, isolated customer bases, about 75% of which are idle in any given week. That fact drives every choice: one Milvus partition per base with hierarchical caps, HNSW for latency and recall, offloading cold partitions from memory, and recovery by re-embedding from source instead of restoring backups.

## Key takeaways

- Targets: p99 query latency under 500 ms, high write throughput as rows change, horizontal scale to millions of bases, and fully self-hosted for customer privacy.
- Embeddings are roughly 10x the size of the source data, so they live in a separate vector store (Milvus, chosen in late 2024 for self-hosting, partition-based multi-tenancy and separately scalable ingest, index and query).
- One partition per base beats shared partitions with a tenant filter: isolation is physical, deletion is "drop the partition", and no post-query filtering. But at ~100k partitions in one collection, partition creation went from ~20 ms to ~250 ms and loads took 30+ s.
- Fix with hierarchical caps: at most 1,000 partitions per collection and 400 collections per cluster (400k bases per cluster); add clusters instead of stuffing more partitions in. Any flat namespace eventually needs another level of grouping.
- The vector store knows nothing about permissions: it returns row IDs, and the app checks access when it fetches the real rows from the primary database.
- Index triangle (memory vs latency vs recall): HNSW is fast with 99-100% recall but all in RAM; IVF-SQ8 compresses floats from 4 bytes to 1 at a recall cost; DiskANN keeps the index on SSD at higher latency. The 500 ms p99 and quality needs pointed to HNSW.
- HNSW's memory bill was made affordable by measurement: only ~25% of bases are touched weekly, so cold partitions are offloaded to storage and reloaded in seconds when opened. This only works because access is bursty and bimodal.
- Recovery = spin up a fresh cluster and re-run the existing async embedding pipeline, hottest bases first and the rest lazily on access; the same path covers corruption, embedding-model migrations and data-residency moves.

## Links

- [Productionizing Semantic Search: How We Built and Scaled Vector Infrastructure at Airtable](https://milvus.io/blog/productionizing-semantic-search-how-we-built-and-scaled-vector-infrastructure-at-airtable.md) — Airtable engineering's own account, published on the Milvus blog, which the case study is based on (not read: fetch limit).
- What is Airtable? — Background reference linked from the post; only a tracking link in the email (not read: failed).

## Packages and tools

- [Milvus](https://github.com/milvus-io/milvus) — Open-source, self-hostable vector database with partitions, separately scalable components and memory offloading of partitions · area: databases-orms
- [WorkOS AuthKit](https://workos.com/docs/authkit) — Sponsor item: adds support for auth.md, a Markdown file at a service root that lets AI agents discover OAuth metadata and scopes to register and sign in · area: security

## Worth learning next

- HNSW parameters (M, efConstruction, efSearch) and how they trade memory and build time for recall.
- Per-tenant vs shared indexes in pgvector or OpenSearch, and when a tenant-ID filter is the better choice for many tiny tenants.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-airtable-built-the-search-layer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6a146e95ebd40)
