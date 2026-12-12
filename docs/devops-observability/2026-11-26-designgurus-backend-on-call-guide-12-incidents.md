---
title: "The Backend Engineer's On-Call Guide: 12 Incidents and How to Handle Them"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-26
topic: devops-observability
tags: [incident-response, on-call, retries, connection-pooling, debugging]
link: "https://designgurus.substack.com/p/the-backend-engineers-on-call-guide"
gmail_thread: "1a21823a64b9b89c"
---

## Summary

A field guide arguing that most production outages fall into about a dozen recurring patterns, each with a recognizable fingerprint in metrics and logs. It first lays out a generic debugging method (stabilize, build a timeline, check golden signals and USE, walk the dependency chain, test hypotheses, write it down), then walks through incidents such as retry storms, connection pool exhaustion and memory leaks with symptoms, confirmation steps, mitigation and permanent fixes.

## Key takeaways

- Stabilize before diagnosing: roll back, flip the flag off or shed load first, but grab a heap/thread dump from one instance before restarting it, since restarts destroy evidence.
- The earliest anomaly on the timeline (deploy, config flip, cron, cert rotation) is usually closer to the root cause than the loudest alert.
- Retry storms are metastable failures: 3 layers x 3 attempts = up to 27 calls per user request. Retry at one layer only, with exponential backoff plus full jitter, a retry budget (about 10% extra load), circuit breakers, deadline propagation and idempotency keys.
- During a retry storm, reduce load rather than add capacity; cold new instances often get swamped too.
- Connection pool exhaustion shows high latency with calm CPU; confirm with pool metrics (active = max, waiters > 0) and many "idle in transaction" sessions in pg_stat_activity. Bigger pools usually make it worse.
- Fixes for pools: size from database capacity (tens, not hundreds), add PgBouncer, set statement/idle-in-transaction/checkout timeouts, and never make network calls while a transaction is open.
- Memory leaks show a sawtooth or steady climb ending in OOM kills; GC pressure raises latency before the kill.

## Links

- [The Backend Engineer's On-Call Guide: 12 Incidents and How to Handle Them](https://designgurus.substack.com/p/the-backend-engineers-on-call-guide) — The article itself, which has no outbound links. The free part gives a general incident method (stabilise, build a timeline, check golden signals, walk dependencies) and covers retry storms and connection pool exhaustion in full; it stops early in the memory-leak incident, and the rest is for paid subscribers.

## Packages and tools

- [PgBouncer](https://www.pgbouncer.org/) — Lightweight connection pooler for PostgreSQL, recommended to sit between many app instances and the database when pools run out. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Open-source relational database; the guide uses its pg_stat_activity view to spot sessions stuck idle in transaction. · area: databases-orms
- [top](https://man7.org/linux/man-pages/man1/top.1.html) — Linux process monitor, suggested for capturing a snapshot of an unhealthy instance before restarting it. · area: cli-terminal

## Worth learning next

- Retry budgets and deadline propagation in Node.js HTTP clients (AbortSignal timeouts, undici/axios retry config).
- PostgreSQL pg_stat_activity, idle_in_transaction_session_timeout and PgBouncer pooling modes.
- Heap snapshots and memory-leak hunting in Node.js containers under Kubernetes memory limits.

## Source

- Issue on the web: https://designgurus.substack.com/p/the-backend-engineers-on-call-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21823a64b9b89c)
