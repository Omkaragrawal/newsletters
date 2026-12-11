---
title: "Cache Writes: Write-Through, Write-Back, Write-Around, and What Facebook Actually Does"
source: "System Design Interview Roadmap"
date: 2026-11-05
topic: system-design
tags: [caching, cache-invalidation, thundering-herd, leases, system-design-interview]
link: "https://systemdr.systemdrd.com/p/cache-writes-write-through-write"
---

## Summary

Covers what happens to a cached copy when the underlying data changes, through the three textbook write strategies and the look-aside pattern Facebook's memcache actually uses. Each strategy is paired with when to use it and how it fails. It closes with an interview framework built on two questions and a short self-check exercise.

## Key takeaways

- Write-through writes cache and database before acknowledging: reads are always fresh, but every write waits on two systems and fills the cache with unread data.
- Write-back acknowledges after the cache write and flushes later: fastest writes, but a cache node failure loses data; fine for counters or telemetry.
- Write-around writes only the database and fills the cache on the next miss: good when new data is rarely read immediately (e.g. uploads served via CDN), at the cost of a first-read miss.
- Facebook's look-aside cache updates the database and then deletes the key, because cached values are often assembled from several queries and deletes are idempotent.
- Leases solve the two delete problems: a delete invalidates an outstanding lease so a late stale set is refused, and only the first missing reader may refill a hot key, preventing a thundering herd.
- Interview framing: is data read right after write, and can a write be lost? Then name the failure mode and how you'd detect it (hit rate after deploys, write latency, DB read rate on hot-key deletes).

## Worth learning next

- Implement cache-aside with delete-on-write in Redis for a Node.js service, with request coalescing for hot keys.
- Redis-based locking or "lease" tokens to prevent stale sets and stampedes.
