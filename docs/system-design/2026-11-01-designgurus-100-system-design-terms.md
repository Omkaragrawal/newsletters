---
title: "100 System Design Terms You Should Be Able to Explain in an Interview"
source: "System Design Nuggets"
date: 2026-11-01
topic: system-design
tags: [system-design-interview, distributed-systems, consistency, databases, reliability]
link: "https://designgurus.substack.com/p/the-system-design-glossary-100-terms"
gmail_thread: "1a193cdbda94d000"
---

## Summary

A glossary of 100 system design terms grouped into core infrastructure, data and storage, distributed systems, and advanced concepts, each defined by its mechanism and the trade-off it introduces. The argument is that precise vocabulary (linearizability, LSM tree, fan-out on read) signals real understanding in interviews. It closes with ways to use the list: check you can define each term, give an example and name its trade-off.

## Key takeaways

- Availability numbers to remember: 99.9% is about 8.7 hours of downtime per year, 99.99% about 52 minutes; error budget is the inverse of the SLO.
- Pairs worth knowing as contrasts: ACID vs BASE, OLTP vs OLAP (row vs columnar), normalization vs denormalization, B-tree (read-friendly) vs LSM tree (write-optimized, compaction cost), at-least-once vs at-most-once vs "exactly-once" (really at-least-once + idempotent consumers).
- Quorum: with N nodes, majority is N/2 + 1; read and write quorums that overlap guarantee a read sees the latest write; five nodes tolerate two failures.
- Fencing tokens (monotonic numbers checked by the resource) stop a paused, stale lock or leader from corrupting state after its lease expires.
- Reliability patterns to name precisely: circuit breaker states (closed, open, half-open), bulkheads (separate pools per dependency), backpressure via bounded queues, DLQ depth as an alert metric.
- Data-movement patterns: outbox (business row + event row in one transaction, relay publishes) and CDC from the WAL (Debezium) for keeping search indexes and services in sync.
- Advanced terms (CRDT vs OT, Merkle-tree anti-entropy, hinted handoff, read repair, consistent core like etcd/ZooKeeper, cell-based architecture) are the differentiators at senior/staff level.

## Links

- [100 System Design Terms You Should Be Able to Explain in an Interview](https://designgurus.substack.com/p/the-system-design-glossary-100-terms) — The article itself, sent in full. Its inline links point only to the author's paid course and to other posts in the same newsletter (on latency, load balancing, sharding, write-ahead logs, idempotency and more), so they are left out; the glossary defines 100 terms in four groups and ends with advice on using it for interview practice.

## Packages and tools

- [NGINX](https://nginx.org/) — Reverse proxy and load balancer given as a standard example of a reverse proxy · area: http-networking
- [HAProxy](https://www.haproxy.org/) — Another common reverse proxy and load balancer named in the glossary · area: http-networking
- [Redis](https://redis.io/) — In-memory store used as the shared counter for rate limiting and for distributed locks with SET NX EX; Redis Cluster gossips for membership · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — LSM-tree database that uses gossip, hinted handoff and read repair · area: databases-orms
- [RocksDB](https://rocksdb.org/) — Embeddable LSM-tree key-value engine listed as a write-optimised store · area: databases-orms
- [LevelDB](https://github.com/google/leveldb) — Google's LSM-tree key-value library, the ancestor of RocksDB · area: databases-orms
- [Pinecone](https://www.pinecone.io/) — Managed vector database for nearest-neighbour search over embeddings · area: databases-orms
- [Weaviate](https://weaviate.io/) — Open-source vector database listed among the main options · area: databases-orms
- [Qdrant](https://qdrant.tech/) — Open-source vector search engine listed among the main options · area: databases-orms
- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension that adds vector columns and similarity search · area: databases-orms
- [Amazon S3](https://aws.amazon.com/s3/) — The canonical object store, also the usual base for data lakes · area: devops-infra
- [Amazon EBS](https://aws.amazon.com/ebs/) — AWS block storage volumes, zone-bound, used for database disks · area: devops-infra
- [Google Persistent Disk](https://cloud.google.com/persistent-disk) — GCP's block storage, the counterpart to EBS · area: devops-infra
- [Amazon Athena](https://aws.amazon.com/athena/) — Serverless SQL engine that queries data lake files in S3 on demand · area: databases-orms
- [Apache Spark](https://spark.apache.org/) — Distributed data processing engine named as a query engine over data lakes · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Row-oriented OLTP database, also the example transactional store in polyglot persistence · area: databases-orms
- [MySQL](https://www.mysql.com/) — Row-oriented OLTP database named alongside PostgreSQL · area: databases-orms
- [Amazon Redshift](https://aws.amazon.com/redshift/) — AWS columnar data warehouse for OLAP workloads · area: databases-orms
- [Google BigQuery](https://cloud.google.com/bigquery) — Columnar, serverless warehouse given as an OLAP engine · area: databases-orms
- [ClickHouse](https://clickhouse.com/) — Open-source columnar database for analytics · area: databases-orms
- [Elasticsearch](https://www.elastic.co/elasticsearch) — Search engine used for full-text search in the polyglot persistence example · area: databases-orms
- [Apache ZooKeeper](https://zookeeper.apache.org/) — Coordination service used for distributed locks and as a consistent core · area: devops-infra
- [etcd](https://etcd.io/) — Raft-based key-value store that serves as a consistent core for coordination · area: devops-infra
- [Apache Kafka](https://kafka.apache.org/) — Event log whose default guarantee is at-least-once delivery · area: messaging-queues
- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Kafka's stream processing library, which approximates exactly-once processing within its bounds · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed message queue with at-least-once delivery · area: messaging-queues
- [Envoy](https://www.envoyproxy.io/) — Proxy deployed as the sidecar in service meshes · area: http-networking
- [Istio](https://istio.io/) — Service mesh built on Envoy sidecars for traffic management, mTLS and observability · area: devops-infra
- [Linkerd](https://linkerd.io/) — Lightweight service mesh named as the other major implementation · area: devops-infra
- [Chaos Monkey](https://github.com/Netflix/chaosmonkey) — Netflix tool that randomly terminates production instances to test resilience · area: testing
- [Debezium](https://debezium.io/) — Open-source change data capture tool that reads the database WAL and emits change events · area: databases-orms

## Worth learning next

- Practise explaining outbox + CDC with Kafka for a Node.js service, including how consumers stay idempotent.
- Read how Cassandra/Dynamo-style systems combine hinted handoff, read repair and Merkle-tree anti-entropy.

## Source

- Issue on the web: https://designgurus.substack.com/p/the-system-design-glossary-100-terms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a193cdbda94d000)
