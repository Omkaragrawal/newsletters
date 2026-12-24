---
title: "Redis Locks: Working, Failure Modes and Real-World Examples"
source: "Engineering At Scale"
date: 2026-05-31
topic: system-design
tags: [distributed-locks, redis, concurrency, fencing-tokens, idempotency]
link: "https://engineeringatscale.substack.com/p/redis-distributed-locks-explained"
gmail_thread: "19e7c5a2e9143355"
---

## Summary

Using a seat-booking system as the example, the post moves from an in-process mutex to a distributed lock stored in Redis, then lists how that lock fails. It shows acquisition with an atomic `SET key value NX` plus a TTL, and safe release with a Lua script that checks the owner before deleting. The core argument is that a Redis lock is an efficiency layer, not a correctness layer: GC pauses, slow work outliving the TTL and Redis crashes or failovers can all let two holders run at once, so the database must still enforce the business rule. It closes with mitigations (lease renewal, fencing tokens, Redlock) and common uses.

## Key takeaways

- Split every design into two layers: an efficiency layer (Redis lock) that saves the database from 100 concurrent attempts on one seat, and a correctness layer (constraints, transactions, conditional `UPDATE ... WHERE status = 'available'`, state machines, idempotency) that must hold even when the lock fails.
- Acquire with `SET lock:<id> <owner> NX PX <ttl>` (atomic, only one wins); release with a Lua script that compares the stored owner and deletes in one step, so a client never deletes someone else's lock.
- Failure modes: a GC pause or slow job can outlive the TTL and let a second client in; a primary can crash before replicating the lock, so replication does not save you.
- Fencing tokens fix stale holders: each acquisition gets a monotonically increasing number and storage rejects writes carrying an older token.
- Lease renewal (a heartbeat that extends the TTL) handles long jobs, but a paused process cannot renew either; Redlock (majority of independent nodes) is debated because it depends on clock and network timing assumptions.
- Typical uses: deduplicating background jobs across instances, flash-sale inventory contention, and cache-stampede protection where one caller refreshes a hot key while others serve stale data.

## Packages and tools

- [Redis](https://github.com/redis/redis) — In-memory store used here for locks via `SET NX` with TTL and Lua scripts for atomic check-and-delete. · area: databases-orms

## Worth learning next

- Implement a lock helper in Node.js with `SET NX PX` and an owner-checking Lua release, then add a database-level guard so a double grant is harmless.
- Read Martin Kleppmann's critique of Redlock and the fencing-token argument.
- Compare leader election built on Redis with etcd or ZooKeeper leases.

## Source

- Issue on the web: https://engineeringatscale.substack.com/p/redis-distributed-locks-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e7c5a2e9143355)
