---
title: "Sharding vs Partitioning vs Replication: A System Design Interview Guide"
source: "System Design Nuggets"
date: 2026-11-03
topic: databases
tags: [sharding, partitioning, replication, consistent-hashing, system-design-interview]
link: "https://designgurus.substack.com/p/sharding-vs-partitioning-vs-replication"
---

## Summary

Separates three terms that are often mixed up: partitioning and sharding split data so each machine holds less, while replication copies data for durability and read scaling. It covers partitioning strategies and their limits on a single node, when sharding is really needed, how to choose a shard key, and the routing options. The emailed part stops at the costs of cross-shard queries; replication modes and the decision guide are in the full post.

## Key takeaways

- Partitioning strategies: range (good for time series, hot latest partition), hash (even spread, painful range queries and resharding), list (by region or tenant, good for compliance), and composite (e.g. month then hash(user_id)).
- Partitioning on one node improves pruning, maintenance and data lifecycle (drop old partitions instead of mass DELETE) but not capacity or availability.
- Exhaust indexing, query tuning, caching, read replicas, vertical scaling and archiving before sharding; it is costly and hard to undo.
- A good shard key has high cardinality, even data and traffic, alignment with common queries, and stable values; timestamps, countries and booleans are bad keys.
- Routing options: hash mod N, consistent hashing with virtual nodes (adding a node moves about 1/N of keys), range-based, directory lookup, or geo; routing lives in a smart client, a proxy (Vitess, mongos) or the database.
- Cross-shard joins become scatter-gather with growing tail latency, so colocate related rows (shard by tenant, keep child rows with parents).

## Worth learning next

- PostgreSQL declarative partitioning for time-series tables behind a Node.js service.
- How Kafka partition keys mirror shard-key choice (hot partitions, ordering per key).
