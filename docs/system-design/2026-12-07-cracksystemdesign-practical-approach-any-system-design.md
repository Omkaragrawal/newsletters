---
title: "A Practical Way to Approach Any System Design Problem"
source: "System Design A to Z"
date: 2026-12-07
topic: system-design
tags: [system-design-interview, capacity-estimation, trade-offs, availability, consistency]
link: "https://cracksystemdesign.substack.com/p/a-practical-way-to-approach-any-system"
gmail_thread: "1a24e2f7c8a866a3"
---

## Summary

A step-by-step method for any design problem: separate functional from quality (non-functional) requirements, estimate scale to find pressure points, break the system into simple modules and justify each, state the trade-offs, then walk through bottlenecks and failure scenarios. The web version goes on to a section on non-functional requirements (availability, latency, consistency, durability, scalability, security), how to draw them out and how they trade against each other.

## Key takeaways

- Non-functional requirements drive the architecture, not the features: the same feature becomes a simple app for an internal report tool and a geo-distributed, cache-heavy system for a global feed. In an interview, pick the two or three NFRs that matter most and show how they shape each component.
- Estimate DAU, peak RPS, read-to-write ratio, daily data growth, retention and which operations are latency-sensitive; the point is to expose pressure points, not to be exact.
- Keep the critical path to what the user needs for a correct response and push email, thumbnails, indexing and analytics to async workers so requests stay fast and work can retry.
- Name trade-offs per feature: replicas buy availability but add replication lag, caches buy latency but complicate invalidation, services buy independent scaling but add operational cost; a feed can be stale, a payment cannot.
- Measure latency at percentiles (p50, p99, p999), not averages; durability means acknowledged data survives failure (replication, write-ahead logs).
- Finish with failure scenarios: a crashed server, a cold cache, a queue growing faster than workers drain it, replicas disagreeing.

## Links

- [A Practical Way to Approach Any System Design Problem](https://cracksystemdesign.substack.com/p/a-practical-way-to-approach-any-system) — The post itself, with the full method and the NFR section; no outbound content links.

## Worth learning next

- Mapping NFRs to concrete AWS choices: multi-AZ RDS for availability, ElastiCache for latency, SQS or Kafka for async work.
- Percentile latency monitoring and SLOs (p99 alerts) for Node.js services.

## Source

- Issue on the web: https://cracksystemdesign.substack.com/p/a-practical-way-to-approach-any-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24e2f7c8a866a3)
