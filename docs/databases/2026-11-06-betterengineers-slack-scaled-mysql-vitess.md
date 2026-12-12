---
title: "How Slack Scaled MySQL to 2.3 Million Queries Per Second"
source: "Better Engineering"
date: 2026-11-06
topic: databases
tags: [sharding, case-study, hot-keys, zero-downtime, system-design-interview]
link: "https://betterengineers.substack.com/p/how-slack-scaled-mysql-to-23-million"
gmail_thread: "1a1b08d9b895f702"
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

## Links

- [Scaling Datastores at Slack with Vitess](https://slack.engineering/scaling-datastores-at-slack-with-vitess/) — Slack Engineering's own account of moving from workspace-sharded MySQL clusters to Vitess, starting in 2017; by late 2020 Vitess carried 99% of query load at 2.3M QPS peak with 2 ms median and 11 ms p99, and it was chosen over custom app-level sharding because it kept MySQL while allowing sharding by keys such as channel.
- [How Slack leverages Vitess to keep up with its ever-growing storage needs](https://www.cncf.io/blog/2019/11/25/how-slack-leverages-vitess-to-keep-up-with-its-ever-growing-storage-needs/) — CNCF case study from 2019, mid-migration: Vitess took about seven months to reach production and then served about 45% of Slack's queries (around 20 billion a day, peaks near 500K per second) with roughly 1 ms of added latency, and new features were built on it by default.

## Packages and tools

- [Vitess](https://vitess.io/) — Horizontal sharding and connection-management layer that sits on top of MySQL (VTGate router, VTTablet sidecar, topology service, VReplication for live resharding). · area: databases-orms
- [MySQL](https://www.mysql.com/) — Relational database Slack kept as its storage engine underneath Vitess. · area: databases-orms
- [etcd](https://etcd.io/) — Distributed key-value store that can back the Vitess topology service holding shard and primary state. · area: devops-infra
- [Apache ZooKeeper](https://zookeeper.apache.org/) — Coordination service offered as the alternative backing store for the Vitess topology service. · area: devops-infra
- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column NoSQL store that Slack ruled out because of its large body of MySQL-specific SQL. · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Managed NoSQL store also ruled out for the same SQL-rewrite reason. · area: databases-orms
- [CockroachDB](https://www.cockroachlabs.com/) — Distributed SQL (NewSQL) database ruled out because the team lacked operational experience with it. · area: databases-orms
- [Google Cloud Spanner](https://cloud.google.com/spanner) — Globally distributed SQL database, ruled out for the same operational-familiarity reason. · area: databases-orms

## Worth learning next

- Hash vs range sharding keys and how to detect hot partitions (same problem as hot Kafka partitions).
- Double-write/double-read (shadow read) migration in a Node.js data access layer.

## Source

- Issue on the web: https://betterengineers.substack.com/p/how-slack-scaled-mysql-to-23-million
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b08d9b895f702)
