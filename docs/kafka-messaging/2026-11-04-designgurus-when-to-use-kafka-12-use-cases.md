---
title: "When Should You Use Kafka? 12 Use Cases and When to Choose Something Simpler"
source: "System Design Nuggets"
date: 2026-11-04
topic: kafka-messaging
tags: [kafka, cdc, outbox-pattern, event-driven, exactly-once]
link: "https://designgurus.substack.com/p/kafka-in-system-design-12-use-cases"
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

## Worth learning next

- Implement the transactional outbox with Postgres and a Debezium connector feeding a Node.js consumer.
- Kafka log compaction and tombstones for keeping latest-state topics.
