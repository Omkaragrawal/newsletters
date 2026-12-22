---
title: "A Deep Dive into MongoDB's Architecture"
source: "The Coding Gopher"
date: 2026-12-22
topic: databases
tags: [mongodb, replication, sharding, data-modeling, wal]
link: "https://thecodinggopher.substack.com/p/mongodb-architecture-deep-dive"
gmail_thread: "1a29a685ffb69dc6"
---

## Summary

Explains MongoDB as three stacked systems: the WiredTiger storage engine on each server, replica sets that copy data via the oplog, and a sharding layer that spreads data across replica sets through mongos routers and config servers. It covers document modelling for locality, journaling and checkpoints, elections and write concerns, chunks and the balancer, and how to choose a shard key.

## Key takeaways

- Most production MongoDB problems come from not knowing which layer you are fighting: storage engine, replica set or sharding.
- A query that includes the shard key hits one shard; one that doesn't is scatter-gather to every shard (20 shards means 20 queries and a merge per request). Pick a shard key with high cardinality, evenly spread writes and your main query filter in it; hash monotonically increasing values like timestamps or ObjectIds.
- w: "majority" (the default since 5.0) means an acknowledged write survives any election because the new primary must have it; with w: 1 a failover can roll the write back.
- Failover: heartbeats every 2 s, election after electionTimeoutMillis (10 s), new primary usually within about 12 s; retryWrites=true hides many failovers from the app. Reading from secondaries spreads load but breaks read-your-writes.
- WiredTiger: each collection and index is a B-tree file; writes go to cache plus a journal flushed about every 100 ms (immediately with j: true), checkpoints every 60 s; crash recovery loads the last checkpoint and replays the journal. Default cache is the larger of 50% of (RAM minus 1 GB) or 256 MB.
- Model for locality: data read together lives in one document (16 MB limit); unbounded data (every click) gets its own collection. Single-document writes are atomic; multi-document transactions exist (4.0 replica sets, 4.2 sharded) but a schema that needs them everywhere is fighting the model.
- Chunks are 128 MB by default since 6.0 and the balancer moves them; resharding exists since 5.0 but rewrites the whole collection, so treat the shard key as close to permanent.

## Links

- [A Deep Dive into MongoDB's Architecture](https://thecodinggopher.substack.com/p/mongodb-architecture-deep-dive) — The post itself, read from the email; its other links are course promotions and are left out.

## Packages and tools

- [MongoDB](https://www.mongodb.com/) — Document database whose storage, replication and sharding layers the post explains. · area: databases-orms
- [WiredTiger](https://github.com/wiredtiger/wiredtiger) — MongoDB's default storage engine since 3.2: B-trees, cache, journal, checkpoints, document-level concurrency and compression. · area: databases-orms

## Worth learning next

- Write concerns, read concerns and retryable writes in the Node.js MongoDB driver, and what each means during a failover.
- Shard key design exercise: pick and justify a shard key for a multi-tenant collection with time-ordered inserts.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/mongodb-architecture-deep-dive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29a685ffb69dc6)
