---
title: "ACID, Indexes, Sharding, and 6 Other Database Concepts Every Developer Should Actually Understand"
source: "The Coding Gopher"
date: 2026-09-20
topic: databases
tags: [acid, indexing, isolation-levels, replication, sharding, cap-theorem]
link: "https://thecodinggopher.substack.com/p/acid-indexes-sharding-and-6-other"
gmail_thread: "1a0c7f96b66f1631"
---

## Summary

A field guide to nine database ideas that explain most performance and correctness behaviour: ACID, normalization and deliberate denormalization, indexes, joins and join strategies, transactions and isolation levels, replication, sharding, the CAP theorem, and how SQL, document, key-value, wide-column and graph stores fit different data shapes. The closing point is that each of these is a trade-off against the others, not a setting with one right value.

## Key takeaways

- Run `EXPLAIN` / `EXPLAIN ANALYZE` before guessing why a query is slow; it shows whether an index is used or the table is scanned.
- Index the columns used in WHERE, JOIN and ORDER BY on your hottest queries only; every index slows inserts, updates and deletes and costs disk.
- A hash join builds an in-memory hash table from the smaller input and probes it while scanning the larger one, which is fast for large unsorted inputs but needs memory; joins on unindexed columns are where queries fall over.
- Most apps run at read committed and use stricter isolation (repeatable read, serializable) only around money or inventory, accepting more contention and retries there.
- Asynchronous replication causes the classic "I saved my profile and the reload shows old data" bug when the read hits a lagging replica.
- Sharding by customer or region removes single-machine limits but makes cross-shard queries hard; wait for a measured need.
- Under a network partition the real choice is consistency vs availability; start with a relational database unless you can name the limit you have hit.

## Links

- [ACID, Indexes, Sharding, and 6 Other Database Concepts](https://thecodinggopher.substack.com/p/acid-indexes-sharding-and-6-other) — The post itself; it has no outbound content links beyond a sponsor (not read: from issue text).

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database named as a default for money and inventory workloads · area: databases-orms
- [MongoDB](https://www.mongodb.com/) — Document database for nested, frequently changing record shapes · area: databases-orms
- [Redis](https://redis.io/) — Key-value store for caching and sessions · area: databases-orms
- [SQLite](https://www.sqlite.org/) — Single-file embedded database mentioned as the small end of the spectrum · area: databases-orms

## Worth learning next

- Reproduce read-after-write staleness with a Postgres primary and replica and fix it by routing a user's reads to the primary after a write.
- Compare read committed and serializable for an inventory-decrement endpoint in Node.js and handle serialization failures with retries.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/acid-indexes-sharding-and-6-other
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c7f96b66f1631)
