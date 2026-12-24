---
title: "Event-Driven Systems Are Easy to Build but Hard to Keep Correct"
source: "System Design Classroom"
date: 2026-04-25
topic: kafka-messaging
tags: [event-driven, idempotency, outbox-pattern, ordering, schema-evolution]
link: "https://newsletter.systemdesignclassroom.com/p/event-driven-systems-are-easy-to-build-but-hard-to-keep-correct"
gmail_thread: "19dc47bbd3ccc02a"
---

## Summary

Raul Junco argues that event-driven systems rarely fail as outages; they fail as quiet correctness bugs while the broker and dashboards look healthy. He walks through four such failures: duplicate delivery, out-of-order events, the dual-write problem between database and broker, and schema changes that break consumers silently. For each he gives the standard fix (durable idempotency, per-entity partitioning plus sequence checks, the transactional outbox or CDC, and compatibility-checked schemas with adapters). The common root is designing only the happy path.

## Key takeaways

- Make deduplication durable and atomic with the business update, for example a unique constraint on `event_id` in the same transaction; processing first and recording later reopens the duplicate window on a crash.
- Database dedup stops at the database: emails, payment gateways and webhooks need an idempotency key the external service understands.
- Prefer state-setting operations (`status = SHIPPED`) over increments (`shipped_count += 1`) because they replay safely.
- Kafka orders events only within a partition, so partition by the entity whose timeline matters and carry sequence numbers or aggregate versions so consumers can reject stale or gapped events; rebalances can still reorder side effects.
- Kafka exactly-once does not make a DB write and a broker publish atomic; the transactional outbox (business row + outbox row in one local transaction, published later) is the practical default, with idempotent consumers and an ordered publisher still required.
- Treat events as public contracts: additive optional fields are safe, renames and removals are breaking, and semantic changes with the same shape are the most dangerous; enforce with Avro/Protobuf, a schema registry, CI compatibility checks and adapters for old consumers.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed log; per-partition ordering and exactly-once semantics discussed. · area: messaging-queues
- [Apache Avro](https://avro.apache.org/) — Schema-based serialization used for compatible event evolution. · area: data-validation
- [Protocol Buffers](https://protobuf.dev/) — Schema-based serialization alternative for event contracts. · area: data-validation
- [CodeRabbit Agent for Slack](https://www.coderabbit.ai/) — SDLC agent that lives in Slack (sponsor). · area: ai-llm

## Worth learning next

- Implement a transactional outbox in a Node.js + Postgres service with a poller that publishes to Kafka in order, then add an idempotent consumer.
- Set up a schema registry compatibility check (BACKWARD) in CI for Kafka event schemas.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/event-driven-systems-are-easy-to-build-but-hard-to-keep-correct
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dc47bbd3ccc02a)
