---
title: "10 Cache Concepts for Software Engineers"
source: "System Design One"
date: 2026-01-14
topic: system-design
tags: [caching, cache-invalidation, cdn, ttl, write-through]
link: ""
gmail_thread: "19bbcee11f52eeb4"
---

## Summary

A short checklist mail (wrapped in a subscription sale) listing ten caching concepts: client-side caching (browser cache, service workers), server-side caching (page, fragment and object caches), database caching (row and query caches), application-level caching (data and computed results), distributed caches, CDNs, eviction policies (LFU, LRU, MRU), hierarchical L1/L2 caches, invalidation strategies (TTL, manual, event-based) and write patterns (write-through, write-behind, write-around). It closes by stressing hit ratio as the target and stale data as the main risk.

## Key takeaways

- Invalidation is where most caching bugs live; combine TTL expiry with event-based invalidation and keep a manual purge path for when automation fails.
- Write-through keeps cache and database in step on every write; write-behind writes the cache first and the database asynchronously (fast, but risks loss); write-around skips the cache on writes to avoid churn for data rarely read back.
- LRU evicts the least recently used item, LFU the least often used, MRU the most recently used (useful for scan-like access where the newest item is least likely to be reused).
- Layer caches (client, CDN, app, distributed, database) and size them as L1 small-and-fast plus L2 larger-and-slower; track hit ratio per layer.

## Worth learning next

- Cache stampede protection (request coalescing, jittered TTLs) for a Redis cache in front of a Node.js API.
- Event-based invalidation from a CDC stream (Debezium to Kafka) versus TTL-only caches.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bbcee11f52eeb4)
