---
title: "How Write-Ahead Logging (WAL) Actually Works"
source: "The Coding Gopher"
date: 2026-11-22
topic: databases
tags: [postgres, wal, durability, replication, cdc]
link: "https://thecodinggopher.substack.com/p/how-write-ahead-logging-works"
gmail_thread: "1a1ffea40744d14d"
---

## Summary

Explains how write-ahead logging makes Postgres commits both fast and crash-safe: changes are appended to a sequential log that is flushed before any data page is written. It covers crash recovery by replaying from the last checkpoint, checkpoint and full-page-write tuning, durability settings, and how the same log powers replication, point-in-time recovery and change data capture.

## Key takeaways

- A commit costs one sequential WAL append plus one fsync regardless of how many pages changed; group commit shares a single fsync across concurrent transactions.
- Every WAL record has an LSN; a dirty page cannot be written until WAL up to its LSN is flushed, and LSNs make replay idempotent.
- Postgres needs only redo: uncommitted changes are replayed but stay invisible through MVCC. InnoDB uses redo plus undo logs (ARIES-style).
- Checkpoints run every `checkpoint_timeout` (5 min) or at `max_wal_size` (1 GB); full-page writes after each checkpoint guard against torn pages but inflate WAL. Busy systems often raise `max_wal_size` to 10 GB+.
- `synchronous_commit = off` can lose up to about 600 ms of commits on crash but never corrupts data; `fsync = off` can corrupt the cluster.
- With `wal_level = logical`, logical decoding turns WAL into row change events (e.g. Debezium into Kafka). The same log idea underlies Redis AOF, Raft logs and Kafka.

## Links

- [How Write-Ahead Logging (WAL) Actually Works](https://thecodinggopher.substack.com/p/how-write-ahead-logging-works) — The article itself; it has no outbound references. It explains why databases log each change before touching data pages, how Postgres replays WAL from the last checkpoint after a crash, the checkpoint and durability settings that matter, and how the same log feeds replicas, point-in-time recovery and change data capture.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — The article's main example: redo-only WAL, checkpoints, full-page writes, synchronous_commit and logical decoding. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Its InnoDB engine is contrasted with Postgres for using both redo and undo logs. · area: databases-orms
- [SQLite](https://www.sqlite.org/) — Embedded database with an optional WAL journal mode. · area: databases-orms
- [Redis](https://redis.io/) — In-memory store whose append-only file (AOF) applies the same log-first idea. · area: databases-orms
- [etcd](https://etcd.io/) — Raft-based key-value store whose replicated log is another form of write-ahead log. · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform built around an append-only log, and the usual sink for CDC events. · area: messaging-queues
- [Debezium](https://debezium.io/) — CDC platform that reads Postgres logical decoding output and publishes row changes to Kafka. · area: databases-orms

## Worth learning next

- CDC with Debezium from Postgres into Kafka for event-driven Node.js services.
- Point-in-time recovery and WAL settings on AWS RDS / Aurora.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-write-ahead-logging-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ffea40744d14d)
