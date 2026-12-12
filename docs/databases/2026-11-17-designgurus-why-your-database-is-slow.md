---
title: "Why Your Database Is Slow: 20 Common Causes and Their Fixes"
source: "System Design Nuggets"
date: 2026-11-17
topic: databases
tags: [postgres, mysql, indexing, query-performance, n-plus-one]
link: "https://designgurus.substack.com/p/20-database-performance-problems"
gmail_thread: "1a1e9cbc18dda3c3"
---

## Summary

A troubleshooting guide for slow relational databases (PostgreSQL/MySQL terms) built around measuring before changing anything. The email covers the diagnosis workflow and the first query-level problems (missing indexes, unusable indexes, N+1, over-fetching) before it is truncated.

## Key takeaways

- Enable the slow query log and aggregate with `pg_stat_statements` / `performance_schema`; rank by total time (calls x avg), not the single slowest query.
- Read plans with `EXPLAIN (ANALYZE, BUFFERS)`: look for seq scans on large tables, bad row estimates, sorts spilling to disk, nested loops over large inputs.
- Separate "busy" (CPU/IO) from "waiting" (locks, connections, network) and one slow query from everything slow at once.
- Indexes are defeated by functions on columns, leading-wildcard LIKE, implicit type casts, wrong composite order (leftmost prefix) and low selectivity; fix with expression indexes, sargable ranges, equality-first composite columns, trigram/full-text indexes.
- Use `CREATE INDEX CONCURRENTLY` in Postgres to avoid blocking writes, and measure write overhead after adding indexes.
- N+1 queries hide from the slow log; detect via query counts per request and fix with eager loading, `WHERE id IN (...)` batching or DataLoader.

## Links

- [Why Your Database Is Slow: 20 Common Causes and Their Fixes](https://designgurus.substack.com/p/20-database-performance-problems) — The post itself. The free part covers the measure-first workflow and the first four problems (missing indexes, unusable indexes, N+1 and over-fetching); problems 5 to 20 are for paid subscribers, and the post cites no outside sources.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Open-source relational database; the main dialect for the examples, including EXPLAIN (ANALYZE, BUFFERS) and CREATE INDEX CONCURRENTLY · area: databases-orms
- [MySQL](https://www.mysql.com/) — Open-source relational database; the second dialect the examples cover · area: databases-orms
- [pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html) — PostgreSQL extension that aggregates execution statistics per query; used to rank queries by total time · area: databases-orms
- [MySQL Performance Schema](https://dev.mysql.com/doc/refman/8.0/en/performance-schema.html) — MySQL's built-in instrumentation for query and wait statistics; the MySQL counterpart for ranking slow queries · area: databases-orms
- [GraphQL](https://graphql.org/) — Query language and runtime for APIs where the client picks the fields; mentioned as a place where N+1 queries appear · area: http-networking
- [dataloader](https://www.npmjs.com/package/dataloader) — Batches and caches per-request lookups, the usual fix for N+1 resolver or ORM calls; named as a batching fix for N+1 queries · area: utilities

## Worth learning next

- Reading Postgres `EXPLAIN (ANALYZE, BUFFERS)` output in depth.
- Detecting N+1 patterns in Node.js ORMs (Prisma, TypeORM, Sequelize) with query logging.

## Source

- Issue on the web: https://designgurus.substack.com/p/20-database-performance-problems
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e9cbc18dda3c3)
