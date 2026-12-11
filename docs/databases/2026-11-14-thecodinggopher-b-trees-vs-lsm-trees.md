---
title: "B-Trees vs LSM Trees"
source: "The Coding Gopher"
date: 2026-11-14
topic: databases
tags: [b-tree, lsm-tree, storage-engines, write-amplification, rocksdb]
link: "https://thecodinggopher.substack.com/p/b-trees-vs-lsm-trees"
---

## Summary

Compares the two storage-engine structures behind most databases. B-trees (Postgres, MySQL, SQLite) update sorted pages in place, giving cheap predictable reads but paying random page I/O on every write; LSM trees (RocksDB, Cassandra, ScyllaDB) turn writes into sequential appends and pay later through compaction and multi-level reads. It frames the trade-off with read, write and space amplification and gives workload-based guidance.

## Key takeaways

- B+trees use fixed pages (8 KB Postgres, 16 KB InnoDB); 3 to 4 levels cover billions of rows, so point lookups are usually one disk read. Each write rewrites a whole page plus the WAL entry, at a random location; page splits leave pages 50 to 70% full.
- LSM write path: WAL + in-memory memtable (skip list in RocksDB), flushed at ~64 MB to immutable SSTables, merged by background compaction into levels ~10x larger each. Updates are new entries and deletes are tombstones.
- LSM reads may check memtable, L0 and deeper levels; per-SSTable bloom filters and a block cache keep most point reads to one file and make missing-key lookups cheap.
- You cannot minimise write, read and space amplification at once. Leveled compaction (RocksDB default) means ~10 to 30x write amplification but tight reads/space; size-tiered (Cassandra) writes less but can temporarily need ~2x disk.
- LSM doesn't make writes free: cost moves into background compaction I/O and occasional latency spikes.
- Default to B-tree databases for read-heavy OLTP with range queries and secondary indexes; pick LSM for write-heavy append-mostly data (events, metrics, logs, time series) or when storage cost dominates (e.g. MyRocks).

## Worth learning next

- How Kafka's log-structured storage compares to LSM compaction (log compaction vs leveled compaction).
- When to choose Cassandra/ScyllaDB or DynamoDB over Postgres for an event-heavy backend.
