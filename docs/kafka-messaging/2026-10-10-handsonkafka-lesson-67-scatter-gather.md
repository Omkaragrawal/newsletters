---
title: "Lesson 67: The Scatter-Gather Pattern"
source: "Hands On Kafka"
date: 2026-10-10
topic: kafka-messaging
tags: [kafka-streams, interactive-queries, scatter-gather, partial-results]
link: "https://handsonkafka.substack.com/p/lesson-67-the-scatter-gather-pattern"
gmail_thread: "1a124f19f38c7c2e"
---

## Summary

A lesson in an "Uber-lite" Kafka Streams course that ties earlier pieces together: for a "drivers near me" query whose H3 K-ring spans several cells owned by different instances, an orchestrator decides per cell whether to query the local RocksDB store or a peer over RPC, fires everything concurrently, and merges results with honest partial/stale flags. The email covers the context and the naive approach's two failure modes before the solution section (free preview only).

## Key takeaways

- A geo query's K-ring of Resolution-5 cells usually maps to several partition owners, so single-owner lookups don't suffice; scatter to owners, gather and merge.
- Naive fan-out loops over every instance sequentially; with 24 partitions on 8 instances that's up to 8x more RPCs than needed, each paying connection and timeout cost. Use the metadata service to fan out only to owners of the relevant cells, concurrently.
- The silent bug: hardcoding `partial: false, stale: false` on the merged result. If two of five peers timed out and returned degraded empty results, the response looks like a quiet night ("12 drivers" instead of 30) with no exception or log.
- Fix: OR the honesty flags from every sub-result into the aggregate so callers know which parts of the answer are uncertain.
- This class of bug (mis-partitioning, wrong join semantics, dropped honesty flags) produces wrong output rather than errors, so it needs explicit design and tests.

## Links

- [Lesson 67: The Scatter-Gather Pattern](https://handsonkafka.substack.com/p/lesson-67-the-scatter-gather-pattern) — The lesson itself; the email has no outbound links.

## Packages and tools

- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Stream processing library whose interactive queries and host metadata drive the fan-out. · area: messaging-queues
- [RocksDB](https://rocksdb.org/) — Local state store queried with bounded prefix scans. · area: databases-orms
- [H3](https://h3geo.org/) — Uber's hexagonal geospatial index used for cells and K-rings. · area: utilities

## Worth learning next

- Returning explicit partial/degraded flags from fan-out APIs in Node.js (`Promise.allSettled` with per-call timeouts).
- Kafka Streams interactive queries and routing requests to the owning instance.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-67-the-scatter-gather-pattern
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a124f19f38c7c2e)
