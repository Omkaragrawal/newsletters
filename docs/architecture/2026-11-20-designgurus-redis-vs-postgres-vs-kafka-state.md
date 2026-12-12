---
title: "Redis vs PostgreSQL vs Kafka: Where Should Your Application State Live?"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-20
topic: architecture
tags: [redis, postgres, kafka, data-modeling, cqrs]
link: "https://designgurus.substack.com/p/redis-vs-postgresql-vs-kafka-where"
gmail_thread: "1a1f9fc73034d70b"
---

## Summary

A guide to deciding which system should own each piece of application state. It frames Postgres, Redis and Kafka as answers to different questions rather than competitors, explains the core machinery and trade-offs of each, and introduces a classification of state (authoritative, derived, ephemeral, in-flight) before mapping common state types and combination patterns like cache-aside, outbox with CDC and CQRS.

## Key takeaways

- Postgres answers "what is true right now, queryable many ways": WAL durability, ACID, constraints, a planner, MVCC; cost is ms-level latency and a single write primary.
- Redis answers "read or update small state in microseconds": single-threaded atomic commands on rich structures, TTLs, but memory-bound and async replication can lose writes on failover. It is a working set, not a ledger.
- Kafka answers "what happened, in order, and who needs to know": replicated append-only log with replay and fan-out; durable with `acks=all` and `min.insync.replicas=2`; ordering only within a partition; no ad-hoc queries.
- Classify state first: authoritative (orders, payments, accounts) belongs in a durable DB; derived and ephemeral state can live in Redis; in-flight events belong in a log.
- Common mistakes: authoritative data only in Redis, high-churn hot data bloating Postgres, querying Kafka like a database, polling DB tables instead of publishing events.

## Links

- [Redis vs PostgreSQL vs Kafka: Where Should Your Application State Live?](https://designgurus.substack.com/p/redis-vs-postgresql-vs-kafka-where) — The post itself. The free part explains what question each system answers and its internals, then starts the state classification with authoritative state; the remaining categories, combination architectures, anti-patterns and decision framework are for paid subscribers, and the post cites no outside sources.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Open-source relational database; framed as the home for authoritative, queryable state · area: databases-orms
- [Redis](https://redis.io/) — In-memory data structure store; framed as the home for small, fast, rebuildable working state · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Distributed, partitioned commit log for event streaming; framed as the ordered, replayable record of what happened and who needs to know · area: messaging-queues

## Worth learning next

- Transactional outbox with CDC (Debezium) from Postgres to Kafka in a Node.js service.
- Kafka producer durability settings and partition-key design for per-entity ordering.

## Source

- Issue on the web: https://designgurus.substack.com/p/redis-vs-postgresql-vs-kafka-where
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f9fc73034d70b)
