---
title: "Event-Driven Architecture: 20 Principles Every Backend Engineer Should Know"
source: "System Design Nuggets"
date: 2026-12-22
topic: kafka-messaging
tags: [event-driven, idempotency, transactional-outbox, saga, schema-evolution, backpressure]
link: "https://designgurus.substack.com/p/event-driven-architecture-20-principles"
gmail_thread: "1a29e5dd9e8abb21"
---

## Summary

A long guide opens with a customer charged twice because a payment consumer crashed before acknowledging an event and the broker redelivered it: the broker and the service both did what they were told, but nobody defined what a duplicate should do. It then sets out twenty principles in four groups: event design and ownership, delivery and consistency (guarantees, idempotent consumers, the transactional outbox, acknowledgement timing, ordering), failure handling and workflows (retries, dead letter queues, backpressure, eventual consistency, sagas), and operations (replay and retention, monitoring, scaling around partitions, failure testing, and when not to use events at all). It ends by comparing work queues, pub/sub and event streaming.

## Key takeaways

- The broker moves messages; the application owns correctness. Use at-least-once delivery plus idempotent consumers: insert the event ID into a `processed_events` table with a unique key in the same transaction as the business update, and also guard the business operation with its own key (one reward per order, a stable payment-attempt ID) because a producer can emit two events for one operation.
- Fix the dual write with a transactional outbox: commit the business row and the outbox row together, then publish with a polling relay or CDC. The relay can still publish twice after a crash, so the outbox and idempotent consumers belong together.
- Acknowledge or commit offsets only after the effect is durable; with concurrent processing, advance the committed offset only through the contiguous run of finished records, or a crash skips unfinished ones.
- Order only where the business needs it: partition by the entity key (orderId, accountId) and add an entity version so snapshot consumers can drop stale updates; incremental events need buffering or state rebuild instead of skipping.
- Backlog recovery time = backlog / (processing rate − arrival rate): 7.2M events with 12k/s capacity against 10k/s arrivals still takes an hour; matching capacity to the arrival rate only stops growth.
- Exactly-once guarantees end at the broker's boundary; they never cover an external payment provider or email server.
- Watch the age of the oldest pending event and business outcomes ("500 paid orders unconfirmed for 10 minutes") rather than raw lag or CPU; carry event, correlation and causation IDs for tracing.
- Semantic breaking changes pass schema validation (cents silently becoming dollars), so an event contract must define meaning, units and triggers, not just structure.
- Consumers beyond the partition count sit idle, hot keys (one big seller) overload one partition, and more consumers can simply move the bottleneck to the database.

## Links

- [Event-Driven Architecture: 20 Principles Every Backend Engineer Should Know](https://designgurus.substack.com/p/event-driven-architecture-20-principles) — The post itself, read in full from the email; it has SQL for the idempotent consumer and outbox, a full-jitter retry formula, a retention storage estimate (about 77.76 TB for 30 days at 10k events/s of 1 KB with replication factor 3) and a failure-test checklist. Its only outbound link is to a paid course, left out.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Partitioned event log used for the consumer-group parallelism, partition-key ordering and offset-commit examples. · area: messaging-queues
- [Apache Avro](https://avro.apache.org/) — Schema-based serialization format named for managing event schema evolution. · area: data-validation
- [Protocol Buffers](https://protobuf.dev/) — Google's schema-based binary format, another option for versioned event schemas. · area: data-validation
- [JSON Schema](https://json-schema.org/) — Vocabulary for validating JSON event payloads, named alongside a schema registry for compatibility checks. · area: data-validation
- [PostgreSQL](https://www.postgresql.org/) — Used for the `INSERT ... ON CONFLICT DO NOTHING` idempotent-consumer and outbox transaction examples. · area: databases-orms

## Worth learning next

- Implement an outbox relay and idempotent consumer in Node.js with Postgres and KafkaJS, then kill the consumer between commit and offset commit to prove a single business effect
- Out-of-order offset tracking for concurrent Kafka consumers (commit only the contiguous low watermark)
- Saga orchestration vs choreography with compensations, for example with a durable workflow engine

## Source

- Issue on the web: https://designgurus.substack.com/p/event-driven-architecture-20-principles
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29e5dd9e8abb21)
