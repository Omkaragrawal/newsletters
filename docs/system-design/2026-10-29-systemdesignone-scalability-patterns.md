---
title: "Everyone is a scalability expert till traffic spikes"
source: "System Design One"
date: 2026-10-29
topic: system-design
tags: [scalability, sharding, consistent-hashing, replication, cqrs, system-design-interview]
link: "https://newsletter.systemdesign.one/p/scalability-patterns-system-design"
---

## Summary

Part 1 of a series on scalability walks through 11 patterns that come up in system design interviews, each with its benefit, its cost and when to use it. It moves from vertical and horizontal scaling to stateless services, loose coupling, modular and event-driven architecture, and shared-nothing designs. It then covers data-layer scaling with sharding, consistent hashing, replication and CQRS. The closing advice is to find the actual bottleneck, start small, measure, and add patterns only when needed.

## Key takeaways

- Vertical scaling is fastest (no code changes) but has hard limits and a single point of failure; horizontal scaling needs load balancing and a decision about where state lives.
- Keep services stateless by storing sessions in Redis, a database or a signed JWT, avoid sticky sessions, and make operations idempotent.
- Event-driven designs decouple producers from slow consumers but bring late, duplicate and out-of-order events and eventual consistency, so consumers must be idempotent.
- Sharding strategies: hash (even spread, poor range queries), range (good range queries, hot shards), directory (flexible, extra dependency); cross-shard queries become scatter-gather and re-sharding often uses CDC.
- Consistent hashing on a ring with virtual nodes moves only a fraction of keys when nodes join or leave, though hot keys can still unbalance load.
- Replication modes trade latency for durability (async, semi-sync, sync); send read-after-write-sensitive reads to the primary, and use leader election plus fencing tokens for safe failover.
- CQRS separates read and write models (often synced via events) for workloads with very different read/write needs, but it is overkill for simple CRUD.

## Worth learning next

- Running stateless Node.js services behind a load balancer with Kubernetes Horizontal Pod Autoscaler and Redis-backed sessions.
- Kafka-based event-driven design with idempotent consumers, and CQRS read models built from Kafka topics.
