---
title: "B-Trees vs LSM Trees"
source: "The Coding Gopher"
date: 2026-11-14
topic: databases
tags: [b-tree, lsm-tree, storage-engines, write-amplification, rocksdb]
link: "https://thecodinggopher.substack.com/p/b-trees-vs-lsm-trees"
gmail_thread: "1a1d6b7784301f8c"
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

## Links

- [B-Trees vs LSM Trees](https://thecodinggopher.substack.com/p/b-trees-vs-lsm-trees) — The article itself; it has no outbound references. It walks through how B+trees update fixed-size pages in place and how LSM trees buffer writes in a memtable and merge immutable SSTables through compaction, then compares read, write and space amplification and says which workloads suit each.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database cited as a B-tree engine with 8 KB pages. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Relational database whose InnoDB engine is the article's other B-tree example, with 16 KB pages. · area: databases-orms
- [SQLite](https://www.sqlite.org/) — Embedded database listed among the B-tree based engines. · area: databases-orms
- [RocksDB](https://rocksdb.org/) — Embeddable LSM key-value store; the article uses its skip-list memtable, leveled compaction and bloom filters as the reference LSM design. · area: databases-orms
- [LevelDB](https://github.com/google/leveldb) — Google's original embedded LSM key-value library that RocksDB grew out of. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column LSM database, cited for size-tiered compaction. · area: databases-orms
- [ScyllaDB](https://www.scylladb.com/) — Cassandra-compatible LSM database written in C++. · area: databases-orms
- [Bigtable](https://cloud.google.com/bigtable) — Google's wide-column store whose paper popularised the memtable plus SSTable design. · area: databases-orms
- [MyRocks](https://github.com/facebook/mysql-5.6) — MySQL storage engine built on RocksDB, given as the example of choosing LSM to cut storage cost. · area: databases-orms

## Worth learning next

- How Kafka's log-structured storage compares to LSM compaction (log compaction vs leveled compaction).
- When to choose Cassandra/ScyllaDB or DynamoDB over Postgres for an event-heavy backend.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/b-trees-vs-lsm-trees
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d6b7784301f8c)
