---
title: "A Deep Dive into Cassandra's Architecture"
source: "The Coding Gopher"
date: 2026-12-17
topic: databases
tags: [cassandra, consistent-hashing, lsm-tree, tunable-consistency, replication]
link: "https://thecodinggopher.substack.com/p/cassandra-architecture-deep-dive"
gmail_thread: "1a280a868bfefe37"
---

## Summary

How Cassandra works as a leaderless database where any node accepts any read or write: Dynamo-style distribution on a token ring with gossip, Bigtable-style storage with a commit log, memtables and immutable SSTables, per-query tunable consistency, and three layers of repair. It ends with when Cassandra fits and the operational cost you take on.

## Key takeaways

- Overlap rule: if replicas written + replicas read > replication factor, every read touches at least one replica with the latest write. QUORUM + QUORUM with RF 3 (2 + 2 > 3) gives that; ONE + ONE doesn't. Use LOCAL_QUORUM to avoid cross-region waits.
- Writes are cheap because there's no read-before-write or in-place update: append to the commit log, insert into the memtable, acknowledge; memtables flush to immutable SSTables that compaction merges later.
- Reads pay for it: the latest data may be split across the memtable and several SSTables, merged by timestamp (last write wins); in-memory bloom filters skip files that definitely lack the partition.
- Model query-first: one table per query, partitioned so each read hits a single partition; a multi-partition query turns a 2 ms read into a cluster-wide fan-out.
- Tombstone pitfall: deletes are markers purged after `gc_grace_seconds` (10 days by default); if repairs don't run within that window, deleted data can come back.
- Repair layers: hinted handoff (up to 3 hours by default), read repair on disagreement, and anti-entropy `nodetool repair` with Merkle trees streaming only differing ranges.
- Virtual nodes (16 per machine by default since 4.0) spread rebalancing across many neighbours; gossip once a second plus a phi accrual failure detector keeps ring membership current.

## Links

- [A Deep Dive into Cassandra's Architecture](https://thecodinggopher.substack.com/p/cassandra-architecture-deep-dive) — The post itself, with no outbound content links: token ring and vnodes, gossip, coordinators and consistency levels, write and read paths, compaction strategies, repair, and fit and trade-offs.

## Packages and tools

- [Apache Cassandra](https://cassandra.apache.org/) — Leaderless wide-column database combining Dynamo distribution and Bigtable storage; 5.0 adds unified compaction. · area: databases-orms

## Worth learning next

- Compare Cassandra's LSM write path with Postgres's B-tree plus WAL for a write-heavy event table.
- Consistent hashing with virtual nodes, and how the same idea appears in Kafka partition assignment and DynamoDB.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/cassandra-architecture-deep-dive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a280a868bfefe37)
