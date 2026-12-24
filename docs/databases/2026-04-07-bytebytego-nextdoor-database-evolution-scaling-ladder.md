---
title: "Nextdoor's Database Evolution: A Scaling Ladder"
source: "ByteByteGo"
date: 2026-04-07
topic: databases
tags: [postgresql, connection-pooling, read-replicas, caching, cdc, sharding]
link: "https://blog.bytebytego.com/p/nextdoors-database-evolution-a-scaling"
gmail_thread: "19d6896e26e1862c"
---

## Summary

A walk up the rungs Nextdoor climbed as its PostgreSQL setup grew: a single big instance, then PgBouncer connection pooling, then a primary with read replicas, then a Valkey look-aside cache with versioned writes, a CDC-driven reconciler, and finally sharding by neighborhood id. The thread running through it is that each speed-up creates a new consistency problem, and each consistency problem needs its own safety net.

## Key takeaways

- Postgres's process-per-connection model is often the first wall, before data size: thousands of app workers mean thousands of OS processes, so a pooler like PgBouncer (thousands of clients sharing a few hundred warm connections) comes before bigger hardware.
- Read-your-writes on async replicas: after a user writes, record the timestamp and send that user's reads to the primary for a short window (a few seconds), then fall back to replicas.
- Look-aside cache values were stored as MessagePack (smaller and faster than JSON, tolerant of new fields) plus Zstd for large payloads, to cut RAM cost.
- To stop stale overwrites, every row carries a `system_version` bumped by a Postgres trigger; a Lua script in Valkey does an atomic compare-and-set and only writes when the incoming version is strictly newer.
- A Debezium CDC stream off the WAL feeds a reconciler that deletes cache keys whose row changed, healing missed or crashed cache updates (eventual consistency as a backstop, not the main path).
- Sharding by neighborhood id is the last rung; it buys write scale at the cost of cross-shard joins. Complexity should be earned one rung at a time.

## Links

- [Scaling relational databases at Nextdoor](https://www.scylladb.com/tech-talk/scaling-relational-databases-at-nextdoor/) — A 16-minute Monster Scale Summit talk by two Nextdoor Core Services engineers on how they grew their relational datastores without disturbing existing business logic or day-to-day development.
- [Features of PgBouncer](https://www.pgbouncer.org/features.html) — Explains session, transaction and statement pooling (and which Postgres features each breaks), plus its small per-connection memory use and online reconfigure/restart without dropping clients.
- [Change data capture](https://en.wikipedia.org/wiki/Change_data_capture) — Defines CDC as patterns for tracking changed rows and lists the ways to do it: timestamp columns, version numbers, status flags, triggers into a queue table, and reading the transaction log.

## Packages and tools

- [PgBouncer](https://www.pgbouncer.org/) — Lightweight PostgreSQL connection pooler with session, transaction and statement modes · area: databases-orms
- [Valkey](https://github.com/valkey-io/valkey) — Open-source in-memory key-value store (Redis fork) used as the look-aside cache · area: databases-orms
- [MessagePack](https://msgpack.org/) — Compact binary serialization format used for cache values · area: utilities
- [Zstandard](https://github.com/facebook/zstd) — Fast compression used for large cached payloads · area: utilities
- [Debezium](https://github.com/debezium/debezium) — CDC platform that streams row changes from the database log · area: messaging-queues

## Worth learning next

- PgBouncer transaction pooling pitfalls with Node.js drivers (prepared statements, session state).
- Debezium + Kafka CDC pipelines for cache invalidation and outbox patterns.
- Versioned compare-and-set writes in Redis/Valkey with Lua or `WATCH`.

## Source

- Issue on the web: https://blog.bytebytego.com/p/nextdoors-database-evolution-a-scaling
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d6896e26e1862c)
