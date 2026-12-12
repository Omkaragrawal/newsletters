---
title: "Lesson 76: Connecting Kafka to WebSockets"
source: "Hands On Kafka"
date: 2026-11-14
topic: kafka-messaging
tags: [kafka, websockets, consumer-groups, rebalancing, idempotency]
link: "https://handsonkafka.substack.com/p/lesson-76-connecting-kafka-to-websockets"
gmail_thread: "1a1d85301f72d35f"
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

## Links

- [Lesson 76: Connecting Kafka to WebSockets](https://handsonkafka.substack.com/p/lesson-76-connecting-kafka-to-websockets) — The lesson itself; the free part explains why pushing to WebSockets on the poll thread can trigger rebalances and duplicate deliveries, and the fix sits behind the paid section. (not read: paywall)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [KafkaConsumer](https://kafka.apache.org/documentation/#consumerapi) — Kafka's Java consumer client, used raw here instead of a framework listener. · area: messaging-queues
- [Spring for Apache Kafka](https://spring.io/projects/spring-kafka) — Its `@KafkaListener` annotation is deliberately not used in this lesson. · area: messaging-queues
- [Spring WebSocket messaging](https://docs.spring.io/spring-framework/reference/web/websocket.html) — Provides `SimpMessagingTemplate`, which the lesson also avoids in favour of its own registry. · area: web-frameworks
- [STOMP](https://stomp.github.io) — Simple text messaging protocol; the course runs a hand-rolled STOMP broker over WebSockets with `CONNECT`, `SUBSCRIBE` and `ERROR` frames. · area: http-networking

## Worth learning next

- Decoupling Kafka consumption from slow sinks in Node.js (kafkajs pause/resume, bounded in-memory queues, backpressure).
- Manual offset commits and idempotent consumers.
- Scaling WebSocket fan-out across instances (Redis pub/sub or Kafka per-instance consumers).

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-76-connecting-kafka-to-websockets
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d85301f72d35f)
