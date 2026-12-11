---
title: "Lesson 76: Connecting Kafka to WebSockets"
source: "Hands On Kafka"
date: 2026-11-14
topic: kafka-messaging
tags: [kafka, websockets, consumer-groups, rebalancing, idempotency]
link: "https://handsonkafka.substack.com/p/lesson-76-connecting-kafka-to-websockets"
---

## Summary

A lesson in a ride-hailing course that wires a raw KafkaConsumer reading match events into a WebSocket subscription registry and replay cache. It explains why the naive bridge, which pushes to WebSockets synchronously inside the poll loop with auto-commit, is dangerous, and frames at-least-once redelivery after rebalances as duplicated data that must be handled explicitly. The emailed version stops after the naive approach.

## Key takeaways

- Do not do blocking network writes (such as a WebSocket push to a slow or half-open client) on the thread that calls poll().
- If poll() is not called within max.poll.interval.ms, the group coordinator assumes the consumer is dead and rebalances, reassigning all its partitions.
- One stalled client can therefore trigger a rebalance that redelivers the whole in-flight batch to another instance, double-pushing messages already delivered.
- Auto-commit fires on a timer regardless of whether processing succeeded, so it does not protect against loss or duplicates.
- At-least-once consumption requires explicit dedup (e.g. by event id) before pushing to users.
- Derive staleness flags on replayed data from the Kafka record's event timestamp, not ingestion time.

## Worth learning next

- Decoupling Kafka consumption from slow sinks in Node.js (kafkajs pause/resume, bounded in-memory queues, backpressure).
- Manual offset commits and idempotent consumers.
- Scaling WebSocket fan-out across instances (Redis pub/sub or Kafka per-instance consumers).
