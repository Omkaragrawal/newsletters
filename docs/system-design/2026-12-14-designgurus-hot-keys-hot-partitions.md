---
title: "Why Sharded Systems Still Hit Bottlenecks: A Guide to Hot Keys and Partitions"
source: "System Design Nuggets"
date: 2026-12-14
topic: system-design
tags: [hot-keys, sharding, partitioning, cascading-failure, scalability]
link: "https://designgurus.substack.com/p/hot-keys-and-hot-partitions-why-adding"
gmail_thread: "1a275a02f126dbdd"
---

## Summary

Sharding splits data by key and quietly assumes traffic splits the same way. When one key or partition gets most of the requests (a celebrity profile, a global counter, today's date as a key), the node that owns it saturates while the rest sit idle, and adding shards does not help. The guide covers the arithmetic of the hottest shard, why averages hide the problem, and the retry and failover loop that spreads it; the full piece (detection, salting, bucketing, per-technology notes) continues past the emailed part.

## Key takeaways

- Cluster throughput tops out at C / f, where C is one shard's capacity and f is the share of traffic hitting the busiest shard: with 40% on one shard, 12 shards give only 2.5C, and more shards change nothing.
- A hot partition shows up as shard-level overload, not cluster-level: average CPU and latency look fine while a slice of requests (those touching the hot key) time out like an intermittent bug.
- Skew feeds itself: the hot node slows, clients retry into it, pools fill, health checks fail and its traffic moves to a neighbour, which then fails the same way around the ring.
- Mitigation needs both spreading the load (key choice, salting, bucketing, composite keys) and protection (retry budgets, load shedding, per-key rate limits, bulkheads).
- Capacity planning should be done around the hottest key, not the average key; test with Zipf-shaped load rather than uniform load.

## Links

- [Why Sharded Systems Still Hit Bottlenecks: A Guide to Hot Keys and Partitions](https://designgurus.substack.com/p/hot-keys-and-hot-partitions-why-adding) — The article itself, with no outbound content links. The emailed part defines hot keys, hot partitions and load skew, works through the hottest-shard arithmetic and the cascading retry loop; the rest lists eleven sources of skew, detection with per-partition metrics and heavy-hitter tracking, and fixes for Redis, DynamoDB, Cassandra, MongoDB and Kafka. (not read: from issue text)

## Worth learning next

- Heavy-hitter detection (count-min sketch, top-k) for spotting hot keys in Redis or Kafka
- Write sharding and salting for hot counters in DynamoDB and Postgres
- Retry budgets and load shedding in Node.js services

## Source

- Issue on the web: https://designgurus.substack.com/p/hot-keys-and-hot-partitions-why-adding
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a275a02f126dbdd)
