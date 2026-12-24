---
title: "How Netflix Built a Real-Time Distributed Graph for Internet Scale"
source: "ByteByteGo"
date: 2026-01-21
topic: system-design
tags: [case-study, kafka, flink, cassandra, graph-data, stream-processing]
link: "https://blog.bytebytego.com/p/how-netflix-built-a-real-time-distributed"
gmail_thread: "19be168b1d87e748"
---

## Summary

ByteByteGo walks through Netflix's Real-Time Distributed Graph (RDG), built to connect a member's activity across streaming, live events, games and ads, which lives in siloed per-service databases. The RDG has three layers. Ingestion: the API gateway writes member events to Kafka (Avro with a schema registry, per-topic retention, topics also persisted to Iceberg for backfills), and Flink jobs filter, enrich, turn events into nodes and edges, and deduplicate them in short windows before publishing to Netflix's Data Mesh. Storage: after rejecting Neo4j and Neptune, Netflix emulates the graph on KVDAL, its Cassandra-backed key-value abstraction, storing edges as adjacency lists. Serving and scale: separate namespaces per node and edge type allow independent scaling and isolation.

## Key takeaways

- Model a graph on a key-value store with adjacency lists: record ID = origin node, sorted items = destination nodes with edge properties, so "all titles this member watched" is one lookup and a single edge is a key filter.
- One Flink job consuming every topic was impossible to tune because topics differ wildly in volume; one job per topic, and one Kafka topic per node or edge type, cost more operations but made each piece tunable.
- Deduplicate overlapping node and edge updates inside a small time window (stateful process functions plus timers) before writing, to cut downstream write volume.
- Native graph databases were rejected for operational reasons: Neo4j became memory-hungry past hundreds of millions of records, Neptune's single-writer design bottlenecks real-time multi-region ingest, and Netflix's platform expertise is in relational and document stores.
- One namespace per node and edge type lets each move to its own Cassandra cluster or backend (with EVCache for low latency) and contains failures.
- Scale reported: over 8 billion nodes and 150 billion edges, about 2 million reads and 6 million writes per second, around 27 namespaces on about 12 Cassandra clusters and 2,400 EC2 instances; ingest topics reach up to 1 million messages per second each and Flink writes over 5 million records per second.
- Upserts keep properties such as last-watched timestamps current, and TTLs per namespace, record or item bound graph growth.

## Links

- [How and Why Netflix Built a Real-Time Distributed Graph, Part 2: Building a Scalable Storage Layer](https://netflixtechblog.medium.com/how-and-why-netflix-built-a-real-time-distributed-graph-part-2-building-a-scalable-storage-layer-ff4a8dbd3d1f) — Netflix's own write-up of the storage side: why graph databases were rejected and how KVDAL namespaces and adjacency lists hold the graph. (not read: fetch limit)

Part 1 of the Netflix series (ingesting and processing data streams with Kafka and Flink) is also referenced; its link in the email is a tracking redirect that couldn't be resolved.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Durable, replayable ingestion backbone for member events. · area: messaging-queues
- [Apache Flink](https://flink.apache.org/) — Stream processor that turns events into deduplicated graph nodes and edges. · area: messaging-queues
- [Apache Avro](https://avro.apache.org/) — Record encoding for the Kafka topics, with schemas in a central registry. · area: data-validation
- [Apache Iceberg](https://iceberg.apache.org/) — Table format where topic data is persisted for backfills after Kafka retention. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Storage under KVDAL. · area: databases-orms
- [EVCache](https://github.com/Netflix/EVCache) — Netflix's memcached-based cache used for low-latency namespaces. · area: databases-orms
- [Neo4j](https://neo4j.com/) — Native graph database evaluated and rejected at Netflix's scale. · area: databases-orms
- [Amazon Neptune](https://aws.amazon.com/neptune/) — Managed graph database rejected for its single-writer ingest bottleneck. · area: databases-orms

## Worth learning next

- Adjacency-list modelling in Cassandra or DynamoDB (partition key = node, clustering key = neighbour) and its hot-partition risks.
- Flink stateful windowed deduplication versus Kafka Streams equivalents in a Node.js-friendly stack.
- Schema registries and Avro/Protobuf evolution rules for Kafka topics.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-netflix-built-a-real-time-distributed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be168b1d87e748)
