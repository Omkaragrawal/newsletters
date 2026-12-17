---
title: "Cache-Aside vs. Write-Through vs. Write-Behind"
source: "The Coding Gopher"
date: 2026-12-16
topic: system-design
tags: [caching, cache-invalidation, cache-stampede, redis, consistency]
link: "https://thecodinggopher.substack.com/p/cache-aside-vs-write-through-vs-write"
gmail_thread: "1a27bb9577c27985"
---

## Summary

Caching reads is easy; every hard decision is about writes. The post compares five strategies (cache-aside, read-through, write-through, write-behind, write-around), then covers the invalidation ordering bug that silently serves stale data, cache stampedes and their three fixes, and a short guide to choosing.

## Key takeaways

- In cache-aside, write the database first and then delete the cache key. Deleting first lets a concurrent reader repopulate the cache with the old value and a fresh TTL, serving stale data until it expires with nothing noticing.
- Delete the cache entry, don't update it: two interleaved writers updating the cache can leave a value that was never in the database, while a delete is idempotent and the next read repairs it.
- If the remaining race is unacceptable, use a short TTL as a backstop or drive invalidation from the database change stream so it can't run before commit.
- Cache-aside degrades to slow, not broken, when the cache is down; read-through moves miss handling into the cache layer but a cache outage then takes you down.
- Write-through keeps the cache fresh but pays both latencies and fills the cache with written-but-unread data; it's a dual write without a transaction, so most implementations write the DB first and treat cache failure as non-fatal.
- Write-behind gives fast, coalesced writes (a thousand counter bumps become one DB write) but loses data if the cache dies before flushing: only for view counts, telemetry, last-seen times, never orders. Write-around suits write-heavy, rarely-read data like logs and audit records.
- Cache stampede fixes, cheapest last: a lock so one request recomputes, stale-while-revalidate, and jittered TTLs so keys cached together don't expire together.

## Links

- [Cache-Aside vs. Write-Through vs. Write-Behind](https://thecodinggopher.substack.com/p/cache-aside-vs-write-through-vs-write) — The post itself (public, no outbound content links): five caching strategies with diagrams and code, the delete-before-write ordering bug, stampede fixes and a selection guide.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store most commonly used for the cache-aside pattern described. · area: databases-orms

## Worth learning next

- Implement cache-aside in a Node.js service with write-then-delete, jittered TTLs and a per-key lock (or single-flight) to prevent stampedes.
- Change-data-capture based cache invalidation (for example Debezium from Postgres into Kafka).

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/cache-aside-vs-write-through-vs-write
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27bb9577c27985)
