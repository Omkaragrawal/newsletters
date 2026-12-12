---
title: "How to Prevent Hot Keys and Hot Partitions in Distributed Systems"
source: "System Design Nuggets"
date: 2026-11-24
topic: system-design
tags: [sharding, hot-keys, caching, partitioning, interview-prep]
link: "https://designgurus.substack.com/p/how-to-prevent-hot-keys-and-hot-partitions"
gmail_thread: "1a20e246cf988faf"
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

## Links

- [How to Prevent Hot Keys and Hot Partitions in Distributed Systems](https://designgurus.substack.com/p/how-to-prevent-hot-keys-and-hot-partitions) — The post itself, free in full: why hashing spreads keys but not traffic, how to detect skew, key design to prevent it, separate fixes for hot reads and hot writes, per-system advice and an interview answer outline.
- [Video embedded in the post](https://www.youtube.com/watch?v=1swqkur0V8E) — A video placed in the article as a companion to the written guide on load skew; its page could not be opened, so its exact content is unknown (not read: failed)

## Packages and tools

- [Redis](https://redis.io/) — In-memory data structure store; covers Redis Cluster slot hot spots, MONITOR and INFO commandstats, SCAN and UNLINK for big keys, and replica reads with READONLY · area: databases-orms
- [redis-cli](https://redis.io/docs/latest/develop/tools/cli/) — Redis command-line client; its --hotkeys, --bigkeys and --memkeys options find skewed keys · area: cli-terminal
- [Memcached](https://memcached.org/) — In-memory key-value cache; mentioned alongside Redis for hot-read caching · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — AWS managed key-value database with per-partition throughput limits; covered in the per-system advice on partition keys and write sharding · area: databases-orms
- [DynamoDB Accelerator (DAX)](https://aws.amazon.com/dynamodb/dax/) — In-memory cache in front of DynamoDB; named for absorbing hot reads · area: databases-orms
- [CloudWatch Contributor Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html) — AWS feature that reports the top contributors to traffic, used to find hot DynamoDB keys · area: observability
- [Apache Kafka](https://kafka.apache.org/) — Distributed, partitioned commit log for event streaming; the partition caps consumer parallelism, and salting a hot key trades away per-key ordering · area: messaging-queues
- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column distributed database; nodetool toppartitions and tablestats are named for finding hot partitions · area: databases-orms
- [MongoDB](https://www.mongodb.com/) — Document database; sh.status() is named for checking chunk and shard balance · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Open-source relational database; pg_stat_activity, pg_stat_statements and SKIP LOCKED are named for spotting and easing hot rows · area: databases-orms
- [MySQL](https://www.mysql.com/) — Open-source relational database; covered with PostgreSQL in the relational-database advice on hot rows · area: databases-orms
- [Apache HBase](https://hbase.apache.org/) — Wide-column store on Hadoop; named among the range-partitioned stores in the per-system advice · area: databases-orms
- [Google Cloud Bigtable](https://cloud.google.com/bigtable) — Google's managed wide-column database; named among the range-partitioned stores in the per-system advice · area: databases-orms
- [Google Cloud Spanner](https://cloud.google.com/spanner) — Google's globally distributed SQL database; named among the range-partitioned stores in the per-system advice · area: databases-orms

## Worth learning next

- Sharded counters and write batching in Redis from a Node.js service.
- Kafka partition key design and custom partitioners for skewed tenants.
- DynamoDB partition limits and write sharding.

## Source

- Issue on the web: https://designgurus.substack.com/p/how-to-prevent-hot-keys-and-hot-partitions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20e246cf988faf)
