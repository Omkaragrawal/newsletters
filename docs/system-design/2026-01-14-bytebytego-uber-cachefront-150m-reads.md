---
title: "How Uber Serves over 150 Million Reads per Second from Integrated Cache"
source: "ByteByteGo"
date: 2026-01-14
topic: system-design
tags: [caching, cache-invalidation, cdc, read-your-writes, redis, mysql]
link: "https://blog.bytebytego.com/p/how-uber-serves-over-150-million"
gmail_thread: "19bbd5c72418bcef"
---

## Summary

A breakdown of CacheFront, the Redis cache built into the query engine of Uber's MySQL-based Docstore, which now serves over 150 million reads per second. Reads are cache-aside with partial-miss handling; the hard part is writes. Originally invalidation came only from Flux (CDC tailing the MySQL binlog) plus TTLs, which broke read-your-own-writes and let invalidation failures serve very old data. Uber made conditional updates trackable (soft deletes with tombstones plus strictly monotonic microsecond commit timestamps), so the storage engine can return exactly which row keys a transaction changed and the query engine can invalidate them from the write path. A Cache Inspector that compares delayed binlog events against Redis proved the result, letting teams run 24-hour TTLs at over 99.9% hit rate.

## Key takeaways

- TTL bounds how long an entry lives, not how old its data is: a year-old row cached just before a failed invalidation can be served for the whole TTL.
- Combine three invalidation paths: synchronous (or async) invalidation from the write path, CDC from the binlog as a backstop, and TTL as the last resort.
- Conditional `UPDATE ... WHERE` writes hide which rows change; soft deletes plus a unique monotonic commit timestamp let a cheap indexed query list the changed keys just before commit.
- Never fail a write because cache invalidation failed; keep availability and let the other two paths clean up.
- Measure staleness directly (compare CDC events with cache contents after a delay) before raising TTLs; Uber found essentially zero stale values at 24-hour TTLs.
- Refills from lagging MySQL followers can reintroduce stale data, so the read path's source matters as much as invalidation.
- Supporting tricks: negative caching, pipelined reads, adaptive timeouts, circuit breakers on unhealthy Redis nodes, connection rate limits and compression.

## Links

- [How Uber Serves over 150 Million Reads per Second from Integrated Cache with Stronger Consistency Guarantees](https://www.uber.com/en-GB/blog/how-uber-serves-over-150-million-reads/) — Uber's own post: storage nodes now return changed row keys so the query engine invalidates directly, Flux stays as a backup path, and Cache Inspector let one table run a 24-hour TTL above 99.9% hit rate at about 4x the earlier scale.
- [How Uber Serves Over 40 Million Reads Per Second from Online Storage Using an Integrated Cache](https://www.uber.com/en-IN/blog/how-uber-serves-over-40-million-reads-per-second-using-an-integrated-cache/) — The earlier CacheFront design: opt-in cache-aside, Flux CDC for consistency within seconds, Lua-based timestamp dedup of writes, cross-region warming, negative caching, sharding by partition key; P75 latency fell 75% and one 6M RPS case went from about 60K CPU cores to 3K Redis cores.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store used as CacheFront's cache tier · area: databases-orms
- [MySQL](https://www.mysql.com/) — Storage engine under Docstore; its binlog feeds the Flux CDC pipeline · area: databases-orms

## Worth learning next

- Implementing write-path invalidation plus Debezium/Kafka CDC invalidation for a Postgres-backed Node.js service.
- Read-your-own-writes strategies: session stickiness to the leader, version tokens, or invalidate-then-read.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-uber-serves-over-150-million
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bbd5c72418bcef)
