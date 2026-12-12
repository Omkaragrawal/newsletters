---
title: "Redis Data Types Explained: 8 Types and When to Use Each"
source: "System Design Nuggets"
date: 2026-10-12
topic: databases
tags: [redis, caching, data-structures, message-queues, rate-limiting]
link: "https://designgurus.substack.com/p/eight-redis-data-types-every-backend"
gmail_thread: "1a12f6559a33ed4e"
---

## Summary

A guide to Redis as a data structure server rather than just a cache, covering strings, lists, sets, sorted sets, hashes, streams, bitmaps and HyperLogLog with their internal encodings, key commands and production uses. The email body covers strings, lists and the start of sets in depth; the overview maps each remaining type to the problem it solves.

## Key takeaways

- Map problems to types: leaderboard = sorted set, session store = hash, job queue = list with blocking pops, dedup = set, sliding-window rate limiter = sorted set with timestamps as scores, fan-out = pub/sub or streams, approximate distinct count = HyperLogLog.
- Strings use int encoding for 64-bit integers (INCR works without parsing), embstr for values up to 44 bytes (one allocation), raw beyond that; max value size is 512 MB.
- `SET key value NX EX 30` is the atomic lock primitive; the TTL stops a crashed holder from keeping the lock forever.
- Lists are listpacks when small (<128 elements, <64 bytes each) and quicklists (linked listpack nodes, optional LZF compression) when large.
- Job queue pattern: producers RPUSH, workers BLPOP (no polling, each job to exactly one worker); use LMOVE into a processing list plus a watchdog that requeues stale jobs for crash safety.
- Capped activity feed: LPUSH + LTRIM 0 N + LRANGE for pages.

## Links

- [Redis Data Types Explained: 8 Types and When to Use Each](https://designgurus.substack.com/p/eight-redis-data-types-every-backend) — The post has no outbound content links; it presents Redis as a data structure server and, in the free part, details strings and lists (internal encodings, commands, job queue and feed patterns) before the paywall cuts in during sets.

## Packages and tools

- [Redis](https://redis.io/) — In-memory data structure server; the post covers its strings, lists, sets, sorted sets, hashes, streams, bitmaps and HyperLogLog, with listpack and quicklist encodings · area: databases-orms

## Worth learning next

- Redis Streams with consumer groups vs Kafka for background jobs in Node.js (BullMQ uses lists and streams under the hood).
- Sliding-window rate limiting with sorted sets and Lua scripts.

## Source

- Issue on the web: https://designgurus.substack.com/p/eight-redis-data-types-every-backend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12f6559a33ed4e)
