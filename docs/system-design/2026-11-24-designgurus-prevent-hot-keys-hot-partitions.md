---
title: "How to Prevent Hot Keys and Hot Partitions in Distributed Systems"
source: "System Design Nuggets"
date: 2026-11-24
topic: system-design
tags: [sharding, hot-keys, caching, partitioning, interview-prep]
link: "https://designgurus.substack.com/p/how-to-prevent-hot-keys-and-hot-partitions"
---

## Summary

A thorough guide to load skew: why hashing balances keys but not traffic, so one hot key or partition can saturate a node while the rest of the cluster idles. It covers detection, prevention through key and schema design, separate mitigation strategies for hot reads and hot writes, system-specific advice (Redis, Kafka, DynamoDB, Cassandra, MongoDB, relational DBs) and an interview answer structure.

## Key takeaways

- A key lives on one node, so adding shards never fixes a hot key; real traffic is Zipf-like, time-correlated and event-driven, and null/default keys can create a hot partition in minutes.
- Detect with per-partition metrics and alert on max/median node load ratio; sample requests into top-N sketches (Count-Min, Space-Saving); use `redis-cli --hotkeys`, DynamoDB Contributor Insights, `nodetool toppartitions`, per-partition Kafka lag; load test with Zipfian traffic.
- Prevent: high-cardinality partition keys, composite keys like `(tenant_id, user_id)` or `(sensor_id, day)`, never time-only keys for write-heavy data (hash/bucket prefix), salt only known-hot keys, isolate large tenants, no single-row counters.
- Hot reads are copied: short-TTL local caches with jitter and single-flight refresh, server-assisted client caching, key copies on different slots, read replicas, request coalescing, CDN with origin shield, precomputed results.
- Hot writes are split or buffered: sharded counters summed on read, in-memory batching (one `INCRBY` per interval), append-only events with async aggregation, CRDT counters, short transactions and `SKIP LOCKED`, a queue in front, pre-splitting before launches, per-tenant token buckets.
- Kafka specifics: the partition is the consumer parallelism limit; salting a hot key spreads load but loses per-key ordering; process by finer sub-key inside a consumer worker pool to keep order where needed.

## Worth learning next

- Sharded counters and write batching in Redis from a Node.js service.
- Kafka partition key design and custom partitioners for skewed tenants.
- DynamoDB partition limits and write sharding.
