---
title: "The 8 Most Important Caching Concepts"
source: "The Coding Gopher"
date: 2026-12-10
topic: system-design
tags: [caching, redis, cache-invalidation, thundering-herd]
link: "https://thecodinggopher.substack.com/p/8-most-important-caching-concepts"
---

## Summary

A compact tour of the eight ideas behind almost every caching problem: cache-aside, write-through and write-back, TTLs, eviction, invalidation, stampedes, hot keys, and layered caches. Each comes with a concrete fix or Redis setting.

## Key takeaways

- Cache-aside is the default: on a miss read the DB and populate with a TTL; the cache is never the source of truth. Write-back is fast but loses unflushed writes, so keep it for loss-tolerant data like counters.
- Add 0-10% random jitter to TTLs so keys written together do not expire together.
- Redis defaults to `maxmemory-policy noeviction` (writes error when full); for a pure cache use `allkeys-lru` or `allkeys-lfu`. Redis approximates LRU/LFU by sampling (`maxmemory-samples` 5).
- Invalidate by updating the DB then deleting the key, not setting it; concurrent sets can leave stale values forever. Bound the remaining race with TTLs, delayed double delete, or CDC-driven invalidation.
- Stampede fixes: a rebuild lock (`SET lock:key 1 NX EX 5`), stale-while-revalidate, or probabilistic early refresh.
- Hot keys saturate one node: add a short-TTL in-process cache or replicate the key under suffixed names and read a random copy.
- 90% to 99% hit ratio means 10x less DB traffic, which is why losing a cache can be an outage.

## Worth learning next

- Implementing request coalescing and stale-while-revalidate in a Node.js service with Redis.
- CDC-based cache invalidation using Debezium and Kafka.
