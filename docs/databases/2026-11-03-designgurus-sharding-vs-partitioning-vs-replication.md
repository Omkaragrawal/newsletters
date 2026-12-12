---
title: "Sharding vs Partitioning vs Replication: A System Design Interview Guide"
source: "System Design Nuggets"
date: 2026-11-03
topic: databases
tags: [sharding, partitioning, replication, consistent-hashing, system-design-interview]
link: "https://designgurus.substack.com/p/sharding-vs-partitioning-vs-replication"
gmail_thread: "1a1a20e6b8601cf3"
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

## Links

- [Sharding vs Partitioning vs Replication: A System Design Interview Guide](https://designgurus.substack.com/p/sharding-vs-partitioning-vs-replication) — The article itself, which has no outbound content links. It separates splitting data (partitioning, sharding) from copying it (replication), covers partition strategies, shard keys and routing, and the free part stops at the cost of cross-shard queries.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Supports declarative table partitioning on a single node · area: databases-orms
- [MySQL](https://www.mysql.com/) — Supports native table partitioning · area: databases-orms
- [Oracle Database](https://www.oracle.com/database/) — Commercial database with native partitioning · area: databases-orms
- [SQL Server](https://www.microsoft.com/en-us/sql-server) — Microsoft's database, also listed with native partitioning · area: databases-orms
- [MongoDB](https://www.mongodb.com/) — Document database that shards collections by shard key, with mongos as its router · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Uses consistent hashing so the database itself routes keys to nodes · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Managed store that partitions and routes data internally · area: databases-orms
- [Redis](https://redis.io/) — Redis Cluster splits the keyspace into hash slots across nodes · area: databases-orms
- [Google Cloud Spanner](https://cloud.google.com/spanner) — Range-sharded distributed database that splits and rebalances ranges as they grow · area: databases-orms
- [Apache HBase](https://hbase.apache.org/) — Wide-column store that shards by key range into regions · area: databases-orms
- [CockroachDB](https://www.cockroachlabs.com/) — Distributed SQL database with range-based sharding and built-in routing · area: databases-orms
- [Vitess](https://vitess.io/) — Sharding and routing proxy layer for MySQL · area: databases-orms
- [ProxySQL](https://proxysql.com/) — MySQL proxy that can route queries to shards · area: databases-orms

## Worth learning next

- PostgreSQL declarative partitioning for time-series tables behind a Node.js service.
- How Kafka partition keys mirror shard-key choice (hot partitions, ordering per key).

## Source

- Issue on the web: https://designgurus.substack.com/p/sharding-vs-partitioning-vs-replication
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a20e6b8601cf3)
