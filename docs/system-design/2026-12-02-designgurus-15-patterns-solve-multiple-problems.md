---
title: "15 System Design Patterns That Solve Multiple Problems at Once"
source: "System Design Nuggets (Design Gurus)"
date: 2026-12-02
topic: system-design
tags: [caching, message-queues, trade-offs, scalability, system-design-interview]
link: "https://designgurus.substack.com/p/15-architecture-patterns-that-solve"
---

## Summary

Argues that the patterns worth their complexity are the ones where one mechanism yields several distinct benefits, and gives a framework for spotting them. Patterns earn compound returns when they create distance (a layer between parties), copies, partitions, or a durable record. The email version details caching and message queues, with the problems each solves, why one mechanism covers them all, the costs, and when the pattern is the wrong choice.

## Key takeaways

- Four structural sources of multi-benefit patterns: creating distance (decoupling in time, load, failure, knowledge), creating copies (latency, throughput, availability), creating partitions (scale, fault isolation) and creating a record/log (replay, audit, new views).
- Caching gives latency, backend load reduction (95% hit rate means 20x less backend traffic), cost savings, burst absorption and partial availability, at the cost of staleness, stampedes, cold starts and hot keys.
- Skip a cache when data must always be fresh, reuse is low, or an index/query fix removes the slowness more cheaply.
- A queue is a durable buffer giving time decoupling, burst absorption, failure isolation, retries, independent scaling and load levelling for fragile dependencies.
- Queues require idempotent consumers (at-least-once), explicit ordering/duplicate/poison-message design, and add a broker as a critical dependency; avoid when the caller needs the result now.
- In design reviews and interviews, naming the multiple benefits ("decoupling, burst absorption, retry isolation") is stronger than just "add a queue".

## Worth learning next

- Cache stampede protection (request coalescing, jittered TTLs, stale-while-revalidate) for Redis-backed Node services.
- Idempotent Kafka/SQS consumers and dead-letter queue handling.
