---
title: "Lesson 87: RocksDB Tuning"
source: "Hands On Kafka"
date: 2026-12-23
topic: kafka-messaging
tags: [kafka-streams, rocksdb, memory-management, state-stores, kafka]
link: "https://handsonkafka.substack.com/p/lesson-87-rocksdb-tuning"
gmail_thread: "1a2a12a7c72f773c"
---

## Summary

Explains why a Kafka Streams app with many partitions gets OOM-killed with nothing in its logs: every state store per task opens its own RocksDB instance with its own block cache and memtables, all off the Java heap. The fix is one JVM-wide memory budget: a static shared LRU block cache plus a WriteBufferManager that charges every memtable to that same cache, with index and filter blocks cached at high priority. The lesson walks through the `RocksDBConfigSetter` code, degraded-mode behaviour, rejected alternatives, the KIP-607 metrics to watch, and a lab that compares default vs bounded memory under the same load.

## Key takeaways

- Default RocksDB memory in Kafka Streams scales with task count, not with your settings: 24 tasks × (50 MiB block cache + 3 × 16 MiB memtables) is about 2.3 GiB of native memory that `-Xmx` never limits, so a 4 GiB pod with a 1.5 GiB heap dies to the kernel OOM killer with no heap dump.
- Share one `LRUCache` and one `WriteBufferManager` (passed the cache as its second argument) as static fields in the config setter; then cache, memtables and index/filter blocks all draw from one number, and the manager flushes the biggest memtable across all stores once total use passes about 7/8 of its limit.
- Set `cacheIndexAndFilterBlocks`, `...WithHighPriority` and `pinTopLevelIndexAndFilter` so lookup structures count against the budget but are evicted last; by default they sit outside the cache and escape any cap.
- In `close()`, release only what that store created (the BloomFilter); closing the shared cache hands the next store a freed native pointer and crashes the JVM.
- Use the non-strict cache limit (`strictCapacityLimit=false`) so bursts overshoot briefly instead of failing inserts; a per-store cache of budget ÷ 24 starves hot partitions, and raising `statestore.cache.max.bytes` is the wrong layer because it never touches RocksDB's native memory.
- Size it from the container limit minus heap and metaspace minus allocator headroom; watch `size-all-mem-tables`, `block-cache-usage`, `estimate-table-readers-mem` (should be near 0) and `write-stall-duration-total`. Don't sum cache metrics across stores: a shared cache shows up 24 times.

## Links

- [Lesson 87: RocksDB Tuning](https://handsonkafka.substack.com/p/lesson-87-rocksdb-tuning) — The lesson itself, with the full setter code, metrics table and lab steps. (not read: from issue text)
- [Lesson 87 lab code (uber-lite-p)](https://github.com/sysdr/uber-lite-p/tree/main/lesson87/lesson-87-rocksdb-tuning) — Repo folder with `BoundedMemoryRocksDBConfig`, the read-only `TuningMetricsServer`, a load generator and a `verify.sh` that runs default and bounded modes against 900,000 records and checks the memory bounds. (not read: from issue text)
- KIP-607 — Kafka improvement proposal that added 22 RocksDB property metrics (such as `size-all-mem-tables` and `block-cache-usage`) to the `stream-state-metrics` group so memory bounds can be watched in production. (not read: from issue text; no link in issue)

## Packages and tools

- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Kafka's stream-processing library; opens one RocksDB instance per store per task and exposes `rocksdb.config.setter` for tuning. · area: messaging-queues
- [RocksDB](https://rocksdb.org/) — Embedded LSM key-value store behind Kafka Streams state stores; `LRUCache`, `WriteBufferManager` and `BlockBasedTableConfig` are the knobs used. · area: databases-orms
- [Docker Compose](https://docs.docker.com/compose/) — Starts the local Kafka cluster for the lab. · area: devops-infra
- [Apache Maven](https://maven.apache.org/) — Builds the Java 21 lab project. · area: build-tooling

## Worth learning next

- How container memory limits interact with native (off-heap) memory in Node.js too: Buffers and native addons also escape `--max-old-space-size`, which matters when sizing pods on Kubernetes.
- LSM-tree basics (memtables, SST files, compaction, write stalls) and how they shape write-heavy stores.
- Kafka Streams changelog restore time and standby replicas, the open problem this lesson leaves for the next one.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-87-rocksdb-tuning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a12a7c72f773c)
