---
title: "10 Scaling Bottlenecks Every Backend Engineer Should Know"
source: "System Design Nuggets"
date: 2026-10-15
topic: system-design
tags: [scalability, postgresql, indexing, connection-pooling, caching, background-jobs]
link: "https://designgurus.substack.com/p/10-scaling-bottlenecks-every-backend"
---

## Summary

The article follows a fictional project-management app, SnapTask, as it grows from 500 users on one PostgreSQL database, three app servers and Redis to ten thousand teams in two weeks, and walks through the production problems in the order they tend to appear. For each one it gives the symptom, root cause, how to diagnose it, the fixes, their trade-offs and when each fix is justified. The email covers the first three in full: slow queries from missing foreign-key indexes, exhausted database connections, and CPU-bound API servers. It is cut off at the fourth problem, background jobs backing up behind a single worker, so the remaining bottlenecks are not covered in this note.

## Key takeaways

- A query that is fine on 50,000 rows can turn into a multi-second sequential scan at 8 million; use `EXPLAIN ANALYZE`, `pg_stat_statements` and `log_min_duration_statement` to find it.
- Index foreign keys used in filters; a composite index such as `(project_id, created_at DESC)` serves both the filter and the sort, and `CREATE INDEX CONCURRENTLY` avoids locking the table.
- Connection exhaustion often comes from pool sizes that add up past `max_connections` once background jobs, monitoring and ad-hoc sessions are counted; leave 20-30 spare slots.
- Put PgBouncer in transaction mode in front of Postgres once several app servers share it, but remember that session features like prepared statements and advisory locks break in that mode.
- Set `idle_in_transaction_session_timeout` and avoid holding a transaction open across external API calls.
- When servers are CPU-bound, profile with flame graphs first; cache rendered output keyed by id and version, precompute in background jobs, and move image work to a dedicated service before adding servers.
- Autoscaling has a lag of minutes, so keep spare capacity during known peaks.

## Worth learning next

- Practise reading `EXPLAIN ANALYZE` output and set up `pg_stat_statements` on a Postgres database behind a Node.js service.
- Size a Node.js connection pool (for example `pg` or Prisma) against PgBouncer and Postgres limits across several Kubernetes replicas.
- Profile a CPU-heavy Node.js endpoint with `--cpu-prof` or clinic flame and compare caching against moving the work to a queue worker.
