---
title: "How OpenAI Scaled to 800 Million Users With Postgres"
source: "ByteByteGo"
date: 2026-02-16
topic: databases
tags: [postgresql, read-replicas, connection-pooling, cache-stampede, case-study, scalability]
link: "https://blog.bytebytego.com/p/how-openai-scaled-to-800-million"
gmail_thread: "19c674db744f5345"
---

## Summary

A breakdown of how OpenAI runs ChatGPT's PostgreSQL on a single primary writer with nearly 50 read replicas across regions, handling millions of queries per second for 800 million users without sharding. The strategy has three pillars: keep load off the primary, optimise queries and connections, and stop cascading failures. It also covers how they live with Postgres's MVCC write amplification and table-rewriting schema changes, and how they handle availability with a hot standby and planned cascading replication.

## Key takeaways

- A single-primary Postgres can scale far for read-heavy workloads: OpenAI reached millions of QPS, near-zero replica lag, low double-digit ms p99 and five nines, with one SEV-0 in 12 months (the ImageGen launch, when writes jumped 10x).
- They chose not to shard because it would touch hundreds of endpoints; instead, shardable write-heavy workloads move to Azure Cosmos DB and new tables are not allowed in Postgres at all.
- Kill expensive joins: one 12-table join caused several high-severity incidents. Move join logic into the application, review every ORM-generated query, and set `idle_in_transaction_session_timeout` so idle transactions don't block autovacuum.
- PgBouncer in transaction or statement mode, one Kubernetes deployment per replica behind a Service, co-located in-region, cut average connection time from 50 ms to 5 ms and protects the 5,000-connection limit.
- Cache misses are the classic trigger for a database meltdown: use cache locking/leasing so only one request per missing key goes to Postgres, rate-limit at app, pooler, proxy and query layers, avoid short retry intervals, and let the ORM block specific query patterns for load shedding.
- Schema change rules: only changes that avoid a full table rewrite, a 5-second timeout on every DDL, indexes created and dropped concurrently, and rate-limited backfills even if they take a week.
- Isolate noisy neighbours by routing low- and high-priority traffic to separate instances; WAL fan-out to many replicas loads the primary, hence the move toward cascading replication (replicas relaying WAL), which complicates failover.

## Links

- [Scaling PostgreSQL to power 800 million ChatGPT users](https://openai.com/index/scaling-postgresql/) — OpenAI's own engineering post that this article is based on: the single-primary setup, PgBouncer, cache leasing, schema-change rules and the plan for cascading replication. (not read: fetch limit)

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — The relational database at the centre of the case study; MVCC causes write amplification and bloat under heavy updates. · area: databases-orms
- [PgBouncer](https://www.pgbouncer.org/) — Lightweight Postgres connection pooler, run in transaction or statement mode. · area: databases-orms
- [Azure Cosmos DB](https://azure.microsoft.com/en-us/products/cosmos-db) — Sharded database that takes OpenAI's write-heavy, partitionable workloads. · area: databases-orms
- [Azure Database for PostgreSQL](https://azure.microsoft.com/en-us/products/postgresql) — Managed Postgres hosting the primary, hot standby and replicas. · area: databases-orms
- [Kubernetes](https://kubernetes.io/) — Runs the PgBouncer pods per replica behind a Service. · area: devops-infra

## Worth learning next

- Postgres MVCC, dead tuples and autovacuum tuning, and why updates bloat tables.
- PgBouncer pooling modes and what breaks in transaction mode (prepared statements, session state) with Node.js drivers.
- Request coalescing (single-flight) for cache misses in a Node.js service.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-openai-scaled-to-800-million
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c674db744f5345)
