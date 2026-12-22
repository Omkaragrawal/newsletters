---
title: "Lesson 65: Querying Local RocksDB"
source: "Hands On Kafka"
date: 2026-10-04
topic: kafka-messaging
tags: [kafka-streams, interactive-queries, rocksdb, bloom-filters, rebalancing]
link: "https://handsonkafka.substack.com/p/lesson-65-querying-local-rocksdb"
gmail_thread: "1a1060e4f99d6c70"
---

## Summary

Lesson 65 of the Uber-Lite Kafka Streams course opens up the local read path behind Interactive Queries: reading drivers in one H3 cell out of an embedded RocksDB state store. It shows why the naive `store.all()` plus `startsWith` filter breaks at scale and why swallowing rebalance errors lies to users, then fixes both with a bounded prefix scan and explicit state gating, with metrics, code and a verification script.

## Key takeaways

- `store.all()` is an O(N) walk of the whole partition even when the cell holds 12 drivers; `prefixScan()` (KIP-614, Kafka Streams 3.0+) seeks to the first matching key and reads only that cell.
- Key layout drives query cost: `{h3CellRes5}:{driverId}` keeps a cell's drivers contiguous, and the fixed 15-character prefix makes a RocksDB fixed-length prefix extractor viable.
- Configure `useFixedLengthPrefixExtractor(15)` with `setWholeKeyFiltering(false)` so bloom filters cover the prefix, not whole unique keys, giving an O(1) filter check before any disk read.
- During REBALANCING or RESTORING, `streams.store()` can throw `InvalidStateStoreException`; returning an empty list tells riders "no drivers" when the store is only warming up. Serve what is there marked `partial: true, stale: true`, and return 503 in ERROR or shutdown states.
- Check `streams.state()` before the lookup and catch transitions during the scan too, because state can change mid-query.
- Watch p99 local query latency (alert above 15 ms), block cache hit ratio (below 85%), keys scanned per query (a jump means a fallback to full scans) and the partial-response rate (above 2% outside deploys). The HTTP layer uses virtual threads so blocking RocksDB reads park cheaply.

## Links

- [Lesson 65 code on GitHub](https://github.com/sysdr/uber-lite-p/tree/main/lesson65/uber-lite-lesson65) — Lesson project with the prefix-scan query service, RocksDB config setter and verification script. (not read: from issue text)

## Packages and tools

- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Stream processing library with queryable RocksDB-backed state stores and `prefixScan`. · area: messaging-queues
- [RocksDB](https://rocksdb.org/) — Embedded key-value store under Kafka Streams state stores; prefix extractors and bloom filters tuned here. · area: databases-orms

## Worth learning next

- Returning honest partial or stale responses from Node.js APIs during cache warm-up or failover
- Designing composite keys for range and prefix scans (RocksDB, DynamoDB, Redis)

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-65-querying-local-rocksdb
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1060e4f99d6c70)
