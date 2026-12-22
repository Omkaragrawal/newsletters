---
title: "MVCC, WAL, Raft, and 7 More Database Concepts"
source: "The Coding Gopher"
date: 2026-10-09
topic: databases
tags: [mvcc, wal, consensus, concurrency-control, postgres]
link: "https://thecodinggopher.substack.com/p/mvcc-wal-raft-and-7-more-database"
gmail_thread: "1a11d1ad8b149402"
---

## Summary

A "second layer" field guide to the machinery under database guarantees: MVCC, write-ahead logging, B-trees vs LSM-trees, query optimizers and statistics, Raft consensus, two-phase commit, optimistic vs pessimistic concurrency control, and consistent hashing. The email covers the first seven in full and stops at the start of consistent hashing.

## Key takeaways

- MVCC writes new row versions instead of overwriting, so readers see a snapshot and never block writers; the cost is dead versions that Postgres must VACUUM, and unvacuumed tables bloat. Watch for 32-bit XID wraparound, which forces Postgres read-only to protect data.
- WAL makes durability cheap: append changes sequentially, ack the commit, update data files later, replay the log after a crash. Replicas are often just servers replaying the primary's WAL.
- B-trees (Postgres, MySQL, SQL Server) update in place and balance reads and writes; LSM-trees (Cassandra, RocksDB) buffer writes and flush immutable sorted files, trading read amplification and compaction I/O for write throughput.
- The optimizer picks plans from table statistics; a query that slows down after a bulk import often just needs `ANALYZE`. `EXPLAIN ANALYZE` turns "it's slow" into "it chose a seq scan instead of the index".
- Raft: elect a leader, replicate writes, commit on majority ack; that's why clusters use 3, 5 or 7 nodes. It underpins etcd and CockroachDB.
- 2PC's coordinator is a single point of failure that can leave participants holding locks, which is why queues and eventual consistency are usually preferred across services.
- Pessimistic locking (`SELECT ... FOR UPDATE`) queues contenders and risks deadlocks; optimistic locking (version column checked at commit) scales under low contention but the app must handle retries.

## Links

- [MVCC, WAL, Raft, and 7 More Database Concepts](https://thecodinggopher.substack.com/p/mvcc-wal-raft-and-7-more-database) — The post itself; its other links are a sponsor slot.

## Packages and tools

- [etcd](https://etcd.io/) — Raft-based key-value store named as a consensus example. · area: databases-orms
- [CockroachDB](https://www.cockroachlabs.com/) — Distributed SQL database using Raft. · area: databases-orms
- [RocksDB](https://rocksdb.org/) — LSM-tree storage engine for write-heavy workloads. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column store built on LSM-trees. · area: databases-orms

## Worth learning next

- Postgres autovacuum tuning and monitoring dead tuples and XID age.
- Optimistic locking with a version column in a Node.js ORM (Prisma, TypeORM) and safe retry loops.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/mvcc-wal-raft-and-7-more-database
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11d1ad8b149402)
