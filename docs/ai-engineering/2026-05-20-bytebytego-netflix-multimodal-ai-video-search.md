---
title: "How Netflix is Using Multimodal AI to Power Video Search"
source: "ByteByteGo"
date: 2026-05-20
topic: ai-engineering
tags: [multimodal, hybrid-search, elasticsearch, cassandra, data-pipelines, case-study]
link: "https://blog.bytebytego.com/p/how-netflix-is-using-multimodal-ai"
gmail_thread: "19e4607d93140919"
---

## Summary

ByteByteGo walks through Netflix's in-video search for editors, which finds exact moments (a character, a setting, a line of dialogue) across thousands of hours of raw footage. Netflix runs an ensemble of specialist models (faces, scenes, dialogue, objects) whose outputs differ in type and time span, so the hard part is the pipeline that stores, aligns and indexes them. A three-stage design separates raw ingestion into Cassandra, offline fusion into one-second buckets, and nested-document indexing in Elasticsearch for hybrid keyword plus vector queries at sub-second latency.

## Key takeaways

- When several models describe the same entity in different formats and time ranges, the fusion layer is the hard engineering problem, not the models; normalise everything onto one shared timeline (here fixed one-second buckets) and merge annotations per bucket.
- Decouple ingestion from processing: write raw model output to a high-write store (Cassandra) untouched, then trigger asynchronous fusion jobs by event, so heavy joins never slow intake. The cost is a delay before new footage is fully searchable.
- Make the fusion idempotent and incremental with upserts keyed on (asset ID, time bucket), so re-runs and newly added models update one record per second instead of creating duplicates.
- Bucket size is a precision versus volume trade-off: one-second buckets turn a 2,000-hour archive into 7.2 million records, each holding several annotations.
- Index each bucket as a parent document with child annotations, so one query can require "Joey" (exact keyword) and "kitchen" (vector similarity) inside the same second; expose exact kNN vs ANN, distance metric and confidence thresholds to users.
- For dialogue, layer phrase matching with slop, search-as-you-type n-grams, multi-language stemming and fuzzy matching to absorb fuzzy memory and transcription errors; then post-process with per-episode aggregations and union versus intersection result modes.

## Links

- [Synchronizing the Senses: Powering Multimodal Intelligence for Video Search](https://netflixtechblog.com/powering-multimodal-intelligence-for-video-search-3e0020cf1202) — The Netflix Engineering post this article is based on, describing the ensemble models, temporal bucketing, Cassandra and Elasticsearch pipeline and hybrid query planning. (not read: fetch limit)
- [MediaFM: The Multimodal AI Foundation for Media Understanding at Netflix](https://netflixtechblog.com/mediafm-the-multimodal-ai-foundation-for-media-understanding-at-netflix-e8c28df82e2d) — Netflix's unified audio, video and text foundation model, the alternative to the specialist ensemble that the article mentions. (not read: fetch limit)

## Packages and tools

- [Apache Cassandra](https://cassandra.apache.org/) — Distributed wide-column database used for raw and fused annotation storage · area: databases-orms
- [Elasticsearch](https://github.com/elastic/elasticsearch) — Search engine used for nested-document hybrid keyword and vector queries · area: databases-orms

## Worth learning next

- Hybrid search in practice: combine BM25 and kNN in Elasticsearch or OpenSearch (or Postgres full-text plus pgvector) and compare result quality.
- Event-driven, idempotent pipelines: model a raw-store, async-fusion, index flow with Kafka events and upserts keyed by entity and time window.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-netflix-is-using-multimodal-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e4607d93140919)
