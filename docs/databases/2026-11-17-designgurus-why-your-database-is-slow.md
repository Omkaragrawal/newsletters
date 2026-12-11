---
title: "Why Your Database Is Slow: 20 Common Causes and Their Fixes"
source: "System Design Nuggets"
date: 2026-11-17
topic: databases
tags: [postgres, mysql, indexing, query-performance, n-plus-one]
link: "https://designgurus.substack.com/p/20-database-performance-problems"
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

## Worth learning next

- Reading Postgres `EXPLAIN (ANALYZE, BUFFERS)` output in depth.
- Detecting N+1 patterns in Node.js ORMs (Prisma, TypeORM, Sequelize) with query logging.
