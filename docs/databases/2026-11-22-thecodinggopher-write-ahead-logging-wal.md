---
title: "How Write-Ahead Logging (WAL) Actually Works"
source: "The Coding Gopher"
date: 2026-11-22
topic: databases
tags: [postgres, wal, durability, replication, cdc]
link: "https://thecodinggopher.substack.com/p/how-write-ahead-logging-works"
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

## Worth learning next

- CDC with Debezium from Postgres into Kafka for event-driven Node.js services.
- Point-in-time recovery and WAL settings on AWS RDS / Aurora.
