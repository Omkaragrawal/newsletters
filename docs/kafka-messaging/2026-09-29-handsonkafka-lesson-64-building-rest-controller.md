---
title: "Lesson 64: Building the REST Controller"
source: "Hands On Kafka"
date: 2026-09-29
topic: kafka-messaging
tags: [kafka-streams, interactive-queries, virtual-threads, java, scatter-gather]
link: "https://handsonkafka.substack.com/p/lesson-64-building-the-rest-controller"
gmail_thread: "1a0ec4c755c0bd30"
---

## Summary

Part of the "Uber-Lite" Kafka Streams course (Module 5, interactive queries and RPC). The lesson exposes the nearby-drivers query over HTTP and explains why the obvious Spring `@RestController` that calls the local state store is wrong in three ways: blocking scatter-gather RPC calls exhaust Tomcat's ~200 platform threads, a local-only `store.get()` silently returns empty results for keys owned by other instances, and framework layers hide the network fan-out and timeout handling that matter most. The email stops before the architecture section (free preview only).

## Key takeaways

- A query endpoint over Kafka Streams state is a scatter-gather RPC, not a local lookup; it must route through host metadata to every instance that owns relevant partitions.
- Never return a local-only empty result as if it were complete; flag partial results explicitly.
- Thread-per-request blocking I/O fails under fan-out load; Java 21 virtual threads let many requests wait on network calls without exhausting a fixed pool.
- Keep the transport layer thin so timeouts and fan-out behaviour stay visible.

## Links

- [Lesson 64: Building the REST Controller](https://handsonkafka.substack.com/p/lesson-64-building-the-rest-controller) — the full lesson with the architecture and code.

## Worth learning next

- Kafka Streams `KafkaStreams#queryMetadataForKey` and interactive query routing.
- Virtual threads vs reactive stacks for I/O-heavy Java services.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-64-building-the-rest-controller
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ec4c755c0bd30)
