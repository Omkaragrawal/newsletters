---
title: "PostgreSQL Evolution and Internals: Foundations That Compound Over Decades"
source: "System Design Primer"
date: 2026-12-23
topic: databases
tags: [postgres, wal, durability, database-internals, storage]
link: "https://systemdesignprimer.substack.com/p/postgresql-evolution-and-internals"
gmail_thread: "1a2a12a99655c569"
---

## Summary

A lesson arguing that Postgres survived four generations of storage hardware because its hardest bets sit at two narrow interfaces: a fixed-size 8 KB page and an append-only write-ahead log. The page made sense when disk heads moved and still suits flash, which also dislikes scattered small writes. A commit only appends a small WAL record and returns; the changed page stays in shared buffers and the checkpointer flushes dirty pages later, so crash recovery replays the WAL on top of the last checkpoint. The emailed part stops after these two sections (the rest is behind the paywall).

## Key takeaways

- A commit in Postgres writes one small sequential WAL record, not the changed table pages; durability is bought with an append, and the expensive random page writes happen later in batched background checkpoints.
- The 8 KB page is the unit the buffer manager, lock manager and recovery code all share; a fixed unit gives the storage stack one predictable thing to optimise, which is why SSDs and NVMe helped Postgres without a core rewrite.
- Dirty pages live in shared buffers until the checkpointer writes them, roughly every five minutes by default; after a crash, recovery replays WAL from the last checkpoint, so committed data survives a pulled power cord.
- Good interfaces describe what a database must promise (atomic, durable commits), not what a device happens to do, so they outlive the hardware they were designed on.

## Worth learning next

- WAL tuning in Postgres: `checkpoint_timeout`, `max_wal_size`, `synchronous_commit` and what each trades between write latency and recovery time.
- How the WAL also drives streaming replication and logical decoding (CDC into Kafka with Debezium).
- MVCC and vacuum, the earlier lesson in this series, and how dead tuples interact with page layout.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/postgresql-evolution-and-internals
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a12a99655c569)
