---
title: "How Slack Scaled MySQL to 2.3 Million Queries Per Second"
source: "Better Engineering"
date: 2026-11-06
topic: databases
tags: [sharding, case-study, hot-keys, zero-downtime, system-design-interview]
link: "https://betterengineers.substack.com/p/how-slack-scaled-mysql-to-23-million"
---

## Summary

A case study of Slack's three-year move from home-grown workspace-based MySQL sharding to Vitess. Workspace sharding caused hot shards (one big enterprise on one shard), a shared blast radius, and routing logic coupled to application code. Slack rejected app-level resharding, NoSQL and NewSQL because of years of MySQL-specific SQL and operational know-how, and chose Vitess because it sits on top of MySQL. When query volume jumped 50% in a week in March 2020, the team resharded its busiest keyspace live with under a second of write pause.

## Key takeaways

- Vitess components: VTGate (MySQL-protocol proxy that routes by sharding key, fans out scatter queries), VTTablet (sidecar per MySQL instance for health, failover and query policies), a topology service on etcd/ZooKeeper, and VReplication for streaming data between shards.
- Live resharding: VReplication copies a hot shard into two new ranges while traffic continues, then a brief cutover pauses writes, updates topology and resumes, typically under a second.
- Do not shard by the obvious key: customers are not uniform in size, so sharding messages by channel ID spread load far better than by workspace ID, at the cost of cross-shard queries.
- Migration pattern: start with a low-stakes table (RSS integrations), double-write to old and new stores, backfill, then double-read and diff results before switching traffic.
- Numbers: 2.3M QPS peak (2M reads, 300K writes), 2 ms median and 11 ms p99, about 1 ms added by the proxy, 20B queries per day, 3 years to 99% migration.
- A proxy layer's latency is worth it when its overhead is small relative to p99; it buys failover, pooling, query policies and live resharding.
- Prefer a technology your team can operate; operational familiarity beat technically "superior" CockroachDB, Spanner or Cassandra.

## Worth learning next

- Hash vs range sharding keys and how to detect hot partitions (same problem as hot Kafka partitions).
- Double-write/double-read (shadow read) migration in a Node.js data access layer.
