---
title: "A Good System Design Tackles Down the Hot Path First"
source: "System Design Classroom"
date: 2026-06-13
topic: system-design
tags: [scalability, read-replicas, cache-invalidation, outbox-pattern, replication-lag, read-your-writes]
link: "https://newsletter.systemdesignclassroom.com/p/a-good-system-design-tackles-down-the-hot-path-first"
gmail_thread: "19ec0c2ac1f582c8"
---

## Summary

Raul Junco argues that scaling should start by finding the hot path, the part of the system that gets the most traffic, carries the most business value or hurts most when slow, rather than reaching for Redis, replicas or microservices. Using an e-commerce catalogue, he shows that reads (search, product pages, categories, recommendations) dominate while writes (price, inventory, descriptions) are rare but own correctness. The design that follows splits access patterns inside one application: display reads go through cache and read replicas, decision reads such as checkout price and inventory go to the primary, and writes publish cache-invalidation events through a transactional outbox. He closes with what to measure before changing the architecture.

## Key takeaways

- Separate display reads from decision reads: product pages may use cache and replicas and tolerate brief staleness, but checkout must read price and inventory from the primary or a dedicated consistency path, or a user can see $10 and be charged $12.
- A read/write split is about access patterns, not services; one backend with different paths (cache and replicas for reads, primary for writes) plus more instances behind a load balancer often beats an early microservice split.
- For read-your-writes, route a user's next few reads after an update to the primary so they don't see replica-lagged data.
- Make cache invalidation reliable with the outbox pattern: write the product change and a ProductUpdated event in the same transaction, have a worker publish it, and make the cache consumer idempotent (deleting a key twice is harmless).
- TTL is a safety net, not the correctness mechanism: short TTLs shrink the stale window but raise database load, long TTLs protect the database but keep stale data alive.
- Invalidate-on-write is simpler when several views share data; update-on-write cuts misses but risks cache and database drifting apart.
- Measure before you scale: top endpoints by traffic, queries by database time, flows that slow in spikes, cache hit ratio (for example a 40% hit ratio on product lookups points straight at the read path), and which reads need fresh data.

## Links

- The issue has no content links beyond its sponsor slot (Cline SDK, an open-source agent harness on npm), which is left out.

## Packages and tools

- [Redis](https://redis.io/) — In-memory cache discussed for repeated product and search reads · area: databases-orms

## Worth learning next

- Implementing a transactional outbox in Node.js with PostgreSQL and a Kafka or queue publisher
- Read-your-writes routing and replica-lag monitoring in a Node.js data layer
- Cache stampede protection when invalidating hot keys

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/a-good-system-design-tackles-down-the-hot-path-first
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ec0c2ac1f582c8)
