---
title: "Cache Stampede Prevention: Distributed Locking, Pub/Sub, and Request Coalescing"
source: "Engineering At Scale"
date: 2026-06-08
topic: system-design
tags: [cache-stampede, caching, distributed-locks, redis, thundering-herd]
link: "https://engineeringatscale.substack.com/p/cache-stampede-distributed-locking"
gmail_thread: "19ea7cafb9015215"
---

## Summary

When a hot cache key expires, every client misses at once and recomputes from the database, multiplying load by the number of services times threads until the database falls over. The post builds up defences step by step: a distributed lock so only one client recomputes, smarter waiting for everyone else (longer sleeps, exponential backoff), push-based wake-ups over Redis Pub/Sub, and finally in-process request coalescing so only one thread per process even talks to Redis. Each step is costed in wasted calls and weighed against its complexity.

## Key takeaways

- Start with request coalescing inside each process (a map from key to a pending future; the first thread is the leader, the rest wait on the future), then put a distributed lock across processes; this turns load from services x threads into roughly one call per service.
- Polling for a lock is costly: with a 10 ms poll and a 100 ms recompute, each waiting client makes ~20 wasted GET/SET calls; 1,000 services x 100 threads is about 2 million wasted calls per expiry.
- A longer fixed sleep cuts waste but adds latency (a 50 ms sleep can make a client wait until 140 ms for a value ready at 100 ms); exponential backoff (10, 20, 40, 80 ms...) gets most of the saving with lower average delay.
- Push beats pull under high contention: waiters subscribe to a Redis Pub/Sub channel and the lock holder publishes when the value is set, capping traffic at one notification per instance; but Pub/Sub is fire-and-forget, so waiters still need a timeout and a cache re-check fallback.
- Coalescing's cost is memory: every waiting request is held in process memory until the leader finishes, so bound the wait with a timeout.
- Real stakes: Facebook's 2.5-hour 2010 outage was driven by a feedback loop of cache invalidations hammering a database cluster.

## Links

- [More details on today's outage (Facebook, 2010)](https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/) — A bad config value made an automated fixer send hundreds of thousands of queries per second to one database cluster, and client errors kept deleting cache entries, sustaining the overload; Facebook had to cut traffic to the cluster (taking the site down), recover, and disable the fixer.
- [Redis locks: working, failure modes and real-world examples](https://engineeringatscale.substack.com/p/redis-distributed-locks-explained) — The author's earlier post on how Redis locks work and fail, which this one builds on (see the note [Redis Locks](../system-design/2026-05-31-engineeringatscale-redis-locks-failure-modes.md)).

## Packages and tools

- [Redis](https://github.com/redis/redis) — Cache, lock store (SET NX with expiry) and Pub/Sub channel for waking waiters. · area: databases-orms

## Worth learning next

- Implement a per-key in-flight promise map in Node.js (the JS equivalent of the leader/future pattern) in front of a Redis cache, and add a lock with TTL across instances.
- Compare with probabilistic early expiration (XFetch) and stale-while-revalidate, which avoid locking entirely.
- Look at Redis Streams or keyspace notifications as a more durable alternative to Pub/Sub for wake-ups.

## Source

- Issue on the web: https://engineeringatscale.substack.com/p/cache-stampede-distributed-locking
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ea7cafb9015215)
