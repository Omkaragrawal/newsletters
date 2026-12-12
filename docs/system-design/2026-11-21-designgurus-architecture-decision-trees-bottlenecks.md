---
title: "20 Architecture Decision Trees: Choosing the Right Component for Every Bottleneck"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-21
topic: system-design
tags: [scalability, caching, sharding, performance, adr]
link: "https://designgurus.substack.com/p/20-architecture-decision-trees-choosing"
gmail_thread: "1a1ff2f1f20738e5"
---

## Summary

Argues for choosing system components from a measured bottleneck rather than from fashion, and provides decision trees that start from a symptom (slow reads, slow writes, slow queries, hot rows, fan-out, duplicates and more) and branch on the questions that change the answer. Each leaf names a component, its cost, and the signal to move on. The email body includes the method and the first trees; the rest is on the web.

## Key takeaways

- Method: quantify (RPS, read/write ratio, data growth, p50/p99 targets, staleness and data-loss tolerance), locate the one saturated resource using golden signals and USE, walk the tree from cheapest fix upward, then record the decision as an ADR with a revisit trigger.
- Escalation ladder: fix query/index/algorithm, cache, scale up, read replicas, partition/archive, specialized system, shard, redesign boundaries. Skipping rungs leads to sharding a DB that needed an index.
- Slow reads: fix the plan first; cache-aside with TTL for repeated rarely-changing data (revisit under about 70% hit rate); read replicas if seconds of staleness are fine (route reads to primary briefly after a user's writes); CDC-fed read models for awkward shapes.
- Hot rows (counters, inventory): sub-counters, in-memory batching or atomic Redis counters with flush; for exact balances keep the row and shorten the transaction.
- Heavy writes: batch (multi-row insert, COPY), drop unused indexes, queue non-urgent writes, then partition by time/tenant before sharding.
- Slow query: `EXPLAIN (ANALYZE, BUFFERS)`, check for unused indexes (functions on columns, type mismatch, composite order) and stale statistics.

## Links

- [20 Architecture Decision Trees: Choosing the Right Component for Every Bottleneck](https://designgurus.substack.com/p/20-architecture-decision-trees-choosing) — The post itself. The free part gives the measure-locate-escalate method and the first trees for slow reads, hot rows, heavy writes and the start of slow queries; the remaining trees, master table and interview material are for paid subscribers.
- [Video embedded in the post](https://www.youtube.com/watch?v=lYZNjWRlRto) — A video embedded in the article as a companion to the written decision trees; its page could not be opened, so its exact content is unknown (not read: failed)

## Packages and tools

- [Redis](https://redis.io/) — In-memory data structure store; named for atomic counters and caching in the hot-row and slow-read trees · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Distributed, partitioned commit log for event streaming; named as the log for queuing non-urgent writes and fan-out · area: messaging-queues

## Worth learning next

- Writing ADRs for backend decisions as a lead.
- The USE method and golden signals for diagnosing Node.js services and Postgres.

## Source

- Issue on the web: https://designgurus.substack.com/p/20-architecture-decision-trees-choosing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ff2f1f20738e5)
