---
title: "How to Justify Your System Design Decisions: 15 Principles Every Engineer Should Know"
source: "System Design Nuggets"
date: 2026-10-07
topic: system-design
tags: [system-design-interview, caching, scalability, stateless, data-modelling]
link: "https://designgurus.substack.com/p/15-system-design-principles-to-remember"
gmail_thread: "1a1147b3a03fa3f6"
---

## Summary

A guide arguing that strong system design answers justify each component with a principle and numbers rather than naming it. The emailed part covers the first four of fifteen principles (design for the access pattern, scale horizontally first, cache frequently read data, keep services stateless), each with why it matters, the mechanism and an interview phrasing; the rest is cut off in the email.

## Key takeaways

- "I'd cache here" names a component; "reads are 50:1 over writes, data changes rarely, a miss costs 50 ms, so cache with a TTL matching change frequency" justifies it.
- List every query first (filter, sort order, projection, cardinality) before choosing storage; e.g. message history by conversation newest-first wants a composite index on (conversation_id, timestamp DESC).
- Horizontal scaling removes the single-machine ceiling and single point of failure, but only works with stateless services; all state moves to shared stores (Redis, S3, Postgres).
- Caching maths: 10,000 reads/s at 50 ms is 500 s of DB time per second; a 90% hit rate cuts DB load 90% and average latency from about 50 ms to 5 ms.
- Name cache failure modes: stampede on expiry of a hot key (probabilistic early expiry or a regeneration lock) and staleness (invalidate on write, shorter TTLs).
- Stateful services force sticky routing and lose sessions on failure; store sessions in Redis by session ID instead.

## Links

- [How to Justify Your System Design Decisions: 15 Principles](https://designgurus.substack.com/p/15-system-design-principles-to-remember) — The post itself; the email has no outbound content links.

## Packages and tools

- [Redis](https://redis.io/) — Used in the examples for cache-aside product caching and shared session storage. · area: databases-orms

## Worth learning next

- Cache stampede protection in Node.js (single-flight / request coalescing, early refresh).
- Access-pattern-first data modelling for DynamoDB or Cassandra.

## Source

- Issue on the web: https://designgurus.substack.com/p/15-system-design-principles-to-remember
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1147b3a03fa3f6)
