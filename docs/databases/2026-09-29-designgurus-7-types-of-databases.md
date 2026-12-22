---
title: "7 Types of Databases Every Engineer Should Know: From SQL to Vector Stores"
source: "System Design Nuggets"
date: 2026-09-29
topic: databases
tags: [database-selection, postgresql, key-value, lsm-tree, system-design-interview]
link: "https://designgurus.substack.com/p/7-types-of-databases-every-engineer"
gmail_thread: "1a0ee2dd99c661e9"
---

## Summary

A guide to seven database types (relational, key-value, document, wide-column, graph, time-series, vector), each with mechanism, trade-off, failure mode, best workload and interview phrasing. The email covers relational and key-value stores in full before cutting off (free preview only). Relational: B-tree indexes, write-ahead log for durability and replication, MVCC snapshots, cost-based query planner, and a single-primary write ceiling. Key-value: GET/SET/DELETE only, Redis in-memory hash tables with RDB/AOF persistence, and disk-based stores using LSM trees with memtables, SSTables, bloom filters and compaction.

## Key takeaways

- The wrong database gets more expensive over time because data model, access patterns and team skills grow around it; choose by workload, not familiarity.
- PostgreSQL is a sound default when data is relational, queries will evolve and multi-entity operations need ACID (for example decrementing inventory and creating an order together).
- Relational write throughput is limited by one primary; sharding adds complexity and loses cross-shard joins, so scale reads with replicas first.
- Use `EXPLAIN` to understand the query planner rather than guessing at performance.
- Redis persistence (RDB snapshots, AOF) is weaker than a WAL-backed database; treat it as a cache or session store, not a system of record.
- LSM trees favour writes; reads check several SSTables, helped by bloom filters and periodic compaction.

## Links

- [7 Types of Databases Every Engineer Should Know](https://designgurus.substack.com/p/7-types-of-databases-every-engineer) — the full guide covering all seven types.

## Worth learning next

- MVCC and vacuum behaviour in PostgreSQL.
- When DynamoDB single-table design beats a relational schema.

## Source

- Issue on the web: https://designgurus.substack.com/p/7-types-of-databases-every-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ee2dd99c661e9)
