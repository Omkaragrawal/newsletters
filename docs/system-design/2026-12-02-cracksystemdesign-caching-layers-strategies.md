---
title: "Caching Layers: Cache-Aside, Read-Through, Write-Through, and Write-Back"
source: "System Design A to Z"
date: 2026-12-02
topic: system-design
tags: [caching, cache-invalidation, consistency, system-design-interview]
link: "https://cracksystemdesign.substack.com/p/caching-layers-cache-aside-read-through"
gmail_thread: "1a235c1cb0ad44f3"
---

## Summary

Compares the four core caching strategies by who writes to the cache and when, and what each means for staleness, write latency and durability. A product-price example shows how a missed invalidation produces the classic "changed it in admin, site still shows the old value" bug. It ends with common pitfalls (TTL tuning, stampedes, multi-key invalidation) and how to discuss caching in an interview.

## Key takeaways

- Cache-aside: the app reads cache, on miss loads from DB and populates; on write it updates DB and invalidates/updates the cache. Simple and degrades gracefully if the cache dies, but the first miss pays full latency and forgotten invalidation means silent staleness.
- Read-through: the cache layer loads misses itself; cleaner app code but the cache must know how to reach the backing store.
- Write-through: write cache and DB synchronously before acknowledging; never stale, but every write pays two round trips. Good for balance-like data.
- Write-back/write-behind: acknowledge after writing the cache and flush to DB asynchronously, often batched; very fast writes and fewer DB writes, but a cache crash before flush loses acknowledged data. Suits counters and activity feeds.
- Use TTL as a safety net and explicit invalidation as the primary mechanism; mitigate stampedes with jittered TTLs, single-flight locking or serve-stale-while-refreshing.
- Watch multi-variant cache keys for one entity: invalidating only one variant leaves others stale.

## Links

- [Caching Layers: Cache-Aside, Read-Through, Write-Through, and Write-Back](https://cracksystemdesign.substack.com/p/caching-layers-cache-aside-read-through) — The post has no outbound links; it compares the four caching strategies by who writes to the cache and when, walks through a product price update under cache-aside and write-through, and covers TTL plus explicit invalidation, stampede mitigations and how to argue the choice in an interview.

## Worth learning next

- Implementing single-flight/request coalescing for Redis cache misses in Node.js.
- Event-driven cache invalidation using CDC (e.g. Debezium to Kafka) instead of app-level deletes.

## Source

- Issue on the web: https://cracksystemdesign.substack.com/p/caching-layers-cache-aside-read-through
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a235c1cb0ad44f3)
