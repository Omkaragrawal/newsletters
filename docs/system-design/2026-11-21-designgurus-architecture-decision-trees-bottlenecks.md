---
title: "20 Architecture Decision Trees: Choosing the Right Component for Every Bottleneck"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-21
topic: system-design
tags: [scalability, caching, sharding, performance, adr]
link: "https://designgurus.substack.com/p/20-architecture-decision-trees-choosing"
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

## Worth learning next

- Writing ADRs for backend decisions as a lead.
- The USE method and golden signals for diagnosing Node.js services and Postgres.
