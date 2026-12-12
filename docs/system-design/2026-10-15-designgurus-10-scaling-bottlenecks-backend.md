---
title: "10 Scaling Bottlenecks Every Backend Engineer Should Know"
source: "System Design Nuggets"
date: 2026-10-15
topic: system-design
tags: [scalability, postgresql, indexing, connection-pooling, caching, background-jobs]
link: "https://designgurus.substack.com/p/10-scaling-bottlenecks-every-backend"
gmail_thread: "1a1408b2e3075481"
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

## Links

- [10 Scaling Bottlenecks Every Backend Engineer Should Know](https://designgurus.substack.com/p/10-scaling-bottlenecks-every-backend) — The article itself, which has no outbound content links. It follows a growing app through slow unindexed queries, exhausted Postgres connections and CPU-bound API servers, giving symptom, cause, diagnosis, fixes and trade-offs for each; the free part stops at the start of the background-job backlog problem and the rest is for paid subscribers.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database at the centre of the example; the article diagnoses slow queries with EXPLAIN ANALYZE and tunes max_connections and idle_in_transaction_session_timeout. · area: databases-orms
- [pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html) — Postgres extension that tracks execution statistics per query, used to find the statements consuming the most database time · area: observability
- [PgBouncer](https://www.pgbouncer.org/) — Lightweight Postgres connection pooler; in transaction mode many client connections share a small pool of real backend connections · area: databases-orms
- [Redis](https://redis.io/) — In-memory store used for session data and for caching rendered Markdown keyed by comment id and version · area: databases-orms
- [Datadog](https://www.datadoghq.com/) — Monitoring and APM platform; its p99 latency alert is the first sign of trouble in the story · area: observability
- [New Relic](https://newrelic.com/) — APM tool named for tracing requests and seeing time spent per function · area: observability
- [Honeycomb](https://www.honeycomb.io/) — Observability and tracing service named alongside Datadog and New Relic for finding CPU hot spots · area: observability
- [Cloudinary](https://cloudinary.com/) — Hosted image processing and delivery service suggested for moving resizing and thumbnailing off the API servers · area: utilities
- [Imgix](https://www.imgix.com/) — Image processing and CDN service offered as an alternative to doing image work on application servers · area: utilities
- [Amazon EC2 Auto Scaling](https://aws.amazon.com/ec2/autoscaling/) — AWS auto scaling groups that add and remove servers with load; the article notes the minutes of lag before new capacity arrives · area: devops-infra
- [Google Cloud managed instance groups](https://cloud.google.com/compute/docs/instance-groups) — GCP's equivalent of auto scaling groups for horizontally scaling VM fleets · area: devops-infra

## Worth learning next

- Practise reading `EXPLAIN ANALYZE` output and set up `pg_stat_statements` on a Postgres database behind a Node.js service.
- Size a Node.js connection pool (for example `pg` or Prisma) against PgBouncer and Postgres limits across several Kubernetes replicas.
- Profile a CPU-heavy Node.js endpoint with `--cpu-prof` or clinic flame and compare caching against moving the work to a queue worker.

## Source

- Issue on the web: https://designgurus.substack.com/p/10-scaling-bottlenecks-every-backend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1408b2e3075481)
