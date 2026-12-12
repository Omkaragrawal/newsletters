---
title: "When Should You Use Kafka? 12 Use Cases and When to Choose Something Simpler"
source: "System Design Nuggets"
date: 2026-11-04
topic: kafka-messaging
tags: [kafka, cdc, outbox-pattern, event-driven, exactly-once]
link: "https://designgurus.substack.com/p/kafka-in-system-design-12-use-cases"
gmail_thread: "1a1a75bf568505f3"
---

## Summary

Frames Kafka as a distributed, partitioned, replicated, append-only commit log rather than a message queue, and derives its use cases from that design: replay, many independent readers, per-key ordering and high sequential throughput. The emailed part includes a refresher on the core pieces and the first use cases (microservice event backbone, change data capture, log and metrics aggregation); the full twelve, plus when not to use Kafka, are in the online post.

## Key takeaways

- Ordering is only per partition; the partition key keeps per-entity order, and consumer-group parallelism is capped by partition count.
- Durability: acks=all with min.insync.replicas=2 means an acknowledged write survives a broker failure; commit offsets after processing for at-least-once.
- Idempotent producers plus transactions give exactly-once inside Kafka, but end-to-end you still need idempotent consumers.
- Event backbone: one topic per event type keyed by entity ID, schemas in a registry with backward-compatible evolution, the transactional outbox for publishing, and correlation IDs for tracing async hops.
- CDC with Debezium reads the binlog/WAL into per-table topics, with compacted topics for latest state; consider publishing outbox events instead of exposing raw tables as a public contract.
- If a problem needs none of replay, multiple readers, ordering or high throughput, Kafka is more machinery than needed.

## Links

- [When Should You Use Kafka? 12 Use Cases and When to Choose Something Simpler](https://designgurus.substack.com/p/kafka-in-system-design-12-use-cases) — The article itself, which has no outbound content links. It recaps Kafka as a replicated commit log and derives use cases from that, covering the event backbone, change data capture and the start of log aggregation before the paywall.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed commit log; the article recaps partitions, consumer groups, acks=all with min.insync.replicas, retention, log compaction and exactly-once transactions · area: messaging-queues
- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Kafka's framework for source and sink connectors, used per database and per destination in the CDC design · area: messaging-queues
- [Debezium](https://debezium.io/) — CDC tool that reads the MySQL binlog or Postgres WAL and publishes row changes to Kafka in commit order · area: databases-orms
- [Apache Avro](https://avro.apache.org/) — Schema-based serialisation format suggested for event schemas in a registry · area: data-validation
- [Protocol Buffers](https://protobuf.dev/) — Google's schema-based serialisation format, the other option for registry-managed event schemas · area: data-validation
- [Elasticsearch](https://www.elastic.co/elasticsearch) — Search index kept in sync from CDC topics and a typical log aggregation sink · area: databases-orms
- [Redis](https://redis.io/) — Cache kept in sync from CDC change streams · area: databases-orms
- [MySQL](https://www.mysql.com/) — Source database whose binlog Debezium reads · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Source database whose WAL Debezium reads · area: databases-orms

## Worth learning next

- Implement the transactional outbox with Postgres and a Debezium connector feeding a Node.js consumer.
- Kafka log compaction and tombstones for keeping latest-state topics.

## Source

- Issue on the web: https://designgurus.substack.com/p/kafka-in-system-design-12-use-cases
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a75bf568505f3)
