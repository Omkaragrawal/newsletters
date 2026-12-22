---
title: "What Happens When Your Cache Goes Down? Redis vs Memcached"
source: "System Design Nuggets"
date: 2026-12-17
topic: system-design
tags: [caching, redis, cache-stampede, interview-prep, concurrency]
link: "https://designgurus.substack.com/p/redis-vs-memcached-how-to-choose"
gmail_thread: "1a2843aa478c58dd"
---

## Summary

A comparison guide framed around a cache outage: a cache cut database CPU from 90% to 15%, then crashed during a node replacement and took the site down for 40 minutes while it refilled. The guide argues the choice between Memcached (a small, disposable, multi-threaded cache) and Redis (a single-threaded data structure server that can also persist, replicate and coordinate) is about what the in-memory layer must be, not raw speed. The email covers the motivation, what each system is, threading and Memcached's memory model; the rest (eviction, persistence, scaling, use cases, licensing, decision guide) continues on the web.

## Key takeaways

- Design the database to survive a cold cache: if losing the cache takes you down, the real bug is total dependence on it, not the lack of cache persistence. Plan warm-up, request coalescing or load shedding for cache restarts.
- Memcached is multi-threaded and uses most cores of one box from a single process; Redis executes commands on one main thread (Redis 6+ only offloads network I/O and parsing), so it scales out by sharding more processes.
- Redis's single-threaded execution makes every command atomic without locks, but one slow command (scanning all keys, sorting a huge set, a long Lua script) stalls every client; watch command complexity.
- Memcached stores opaque byte strings with expiry and LRU eviction, nothing else: no persistence, replication or types. Redis understands its data (hashes, sorted sets, streams, HyperLogLogs, geo, and in Redis 8 JSON, time series, vector sets and a query engine), so it can answer "top ten scores" or "seen this request ID?".
- Memcached's slab allocator avoids fragmentation but wastes space when items sit just above a size-class boundary, and slab imbalance can strand memory when item sizes shift; newer versions rebalance slabs automatically.

## Links

- [Redis vs Memcached: how to choose](https://designgurus.substack.com/p/redis-vs-memcached-how-to-choose) — The full guide on the web, including eviction, persistence, Sentinel and Cluster, use cases beyond caching, licensing and forks as of late 2026, a decision table and interview walkthrough. (not read: from issue text)
- Caching in System Design: 50 Concepts Every Engineer Should Know (System Design Nuggets) — Companion post on cache mechanics, eviction, write patterns and invalidation; only a Substack redirect in the email, so no clean URL. (not read: from issue text)

## Packages and tools

- [Redis](https://redis.io/) — Single-threaded in-memory data structure server with optional persistence, replication, Cluster and pub/sub. · area: databases-orms
- [Memcached](https://memcached.org/) — Multi-threaded, BSD-licensed key-value memory cache with slab allocation and no persistence (1.6 series still maintained). · area: databases-orms

## Worth learning next

- Cache-outage drills for a Node.js API: cold-start load on the database, request coalescing (single-flight) and circuit breakers around the cache client.
- Redis data structures for backend problems beyond caching: rate limiting with sorted sets, idempotency keys with `SET NX EX`, Streams as a lightweight queue.

## Source

- Issue on the web: https://designgurus.substack.com/p/redis-vs-memcached-how-to-choose
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2843aa478c58dd)
