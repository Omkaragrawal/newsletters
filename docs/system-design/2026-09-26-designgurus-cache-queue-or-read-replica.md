---
title: "Cache, Queue, or Read Replica? A Decision Tree for Every Scaling Bottleneck"
source: "System Design Nuggets"
date: 2026-09-26
topic: system-design
tags: [caching, message-queues, replication, scalability, system-design-interview]
link: "https://designgurus.substack.com/p/cache-queue-or-read-replica-a-decision"
gmail_thread: "1a0daff167ab4e2c"
---

## Summary

A decision framework for picking between a cache, a message queue and read replicas by first diagnosing which kind of bottleneck a system has. It names four categories (read load, write load, processing throughput, downstream dependency), the evidence questions that tell them apart, and a full worked cache decision with what a strong interview answer sounds like. Free preview only: the email cuts off as the queue section begins.

## Key takeaways

- Diagnose before prescribing: each tool fixes one bottleneck class and can make the others harder to see (a cache on a write-bound system only adds staleness; a queue on a read-bound one only adds latency; replicas absorb no writes).
- Map categories to tools: read load → cache or replicas; write load → queue; slow synchronous work → queue/async; slow dependency → cache its responses or queue the work.
- Evidence questions: read/write ratio, how concentrated reads are on hot data, whether writes are acknowledged synchronously while triggering slow work, and whether CPU is high in the database or the app.
- A cache pays off only with repeated reads of skewed data (top 10% of items taking ~90% of reads) and tolerance for staleness; unique per-user reads give near-zero hit rates and an extra hop.
- A cache in front of a badly indexed query hides the problem until the next miss; fix the query first.
- A strong answer quantifies it: ~90% reads, top 5,000 products at ~80% of traffic, 1-hour TTL plus active invalidation, ~92% hit rate (~12x less DB load), and bypass the cache at checkout where stale prices cause harm.

## Links

- [Cache, Queue, or Read Replica?](https://designgurus.substack.com/p/cache-queue-or-read-replica-a-decision) — The post itself (paywalled after the cache section).

## Worth learning next

- Measuring bottlenecks in a Node.js service: event-loop lag, DB query time and dependency latency as separate signals.
- Read replicas and replication lag: read-your-writes strategies.

## Source

- Issue on the web: https://designgurus.substack.com/p/cache-queue-or-read-replica-a-decision
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0daff167ab4e2c)
