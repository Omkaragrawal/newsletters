---
title: "Redis in System Design: 8 Patterns, Their Trade-offs, and When to Use Them"
source: "System Design Nuggets"
date: 2026-09-23
topic: databases
tags: [redis, caching, session-management, cache-stampede, rate-limiting]
link: "https://designgurus.substack.com/p/8-redis-patterns-every-backend-engineer"
gmail_thread: "1a0cc04957237316"
---

## Summary

The post treats Redis as a data structure server rather than just a cache and promises eight patterns, each with mechanism, data structure, failure modes and interview phrasing. The email covers cache-aside and session storage in full, with Python examples, and is cut off at the start of distributed rate limiting, so the remaining patterns (including leaderboards, queues and pub/sub) are not covered here.

## Key takeaways

- Each Redis structure maps to a pattern: sorted sets for leaderboards (rank ranges in O(log N + K)), lists with RPUSH/BLPOP for blocking work queues, INCR plus EXPIRE for rate limits, hashes for sessions, pub/sub for notification fan-out.
- Cache-aside: check Redis, on miss read the DB and SETEX with a TTL; delete the key on every write to avoid serving stale data.
- Prevent stampedes on hot keys with probabilistic early refresh or a lock so one request recomputes; add TTL jitter (for example 270-330 s instead of exactly 300) so batches of keys do not expire together.
- Warm the cache before sending traffic to a fresh Redis or new instance, or a cold cache sends all reads to the database at once.
- Store sessions as hashes keyed by a random session ID (HSET/HGETALL, HGET for single fields), with sliding 24-hour expiry reset on each request; this removes sticky routing.
- Session risks: a Redis outage logs everyone out (use Sentinel or Cluster), session fixation (always issue a new random ID at login and delete on logout) and memory growth from abandoned sessions (sliding TTLs plus monitoring).

## Links

- [Redis in System Design: 8 Patterns](https://designgurus.substack.com/p/8-redis-patterns-every-backend-engineer) — The post itself; the email stops at pattern 3 (not read: from issue text).

## Packages and tools

- [Redis](https://redis.io/) — In-memory data structure server behind every pattern · area: databases-orms
- [Redis Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/) — Monitors a primary and promotes a replica on failure · area: databases-orms
- [MessagePack](https://msgpack.org/) — Compact serialisation suggested as an alternative to JSON for cached values · area: utilities

## Worth learning next

- Implement cache-aside with jittered TTLs and a single-flight lock in a Node.js service using ioredis.
- Compare express-session with a Redis store against JWTs for a horizontally scaled API.

## Source

- Issue on the web: https://designgurus.substack.com/p/8-redis-patterns-every-backend-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0cc04957237316)
