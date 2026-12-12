---
title: "Lesson 77: The Slow Consumer Problem"
source: "Hands On Kafka"
date: 2026-11-18
topic: kafka-messaging
tags: [backpressure, websockets, kafka, bounded-queues]
link: "https://handsonkafka.substack.com/p/lesson-77-the-slow-consumer-problem"
gmail_thread: "1a1ecece39306cca"
---

## Summary

A course lesson on fanning Kafka events out to WebSocket clients without letting one slow mobile connection stall dispatch or exhaust memory. It shows why an unbounded per-connection buffer leads to OutOfMemoryError, and replaces it with a bounded per-connection queue, a dedicated writer per connection, and an explicit policy of disconnecting persistently slow consumers, made safe by a replay-on-reconnect path.

## Key takeaways

- Never do blocking socket writes on the Kafka poll thread or a shared dispatcher; isolate each connection's writes on its own (virtual) thread.
- Unbounded per-connection buffers turn "persistently slower than arrival rate" into unbounded heap growth (~25 KB/s per stalled client in the example) and can crash the whole instance.
- Use a bounded queue with non-blocking `offer()`; size it from message size and total memory budget (200 frames x ~50 B caps a connection at ~10 KB).
- Choose an explicit full-queue policy per data shape: coalesce/drop-oldest for "latest value" streams; disconnect for events that cannot be silently superseded.
- Disconnecting is only honest if reconnect replays last known state flagged as stale.
- Monitor per-connection queue depth, slow-consumer disconnect counts, replay rate correlation and heap plateau.

## Links

- [Lesson 77 Uber-Lite source code](https://github.com/sysdr/uber-lite-p/tree/main/lesson77/uber-lite-lesson77) — The lesson's companion project, with the bounded per-connection queue, the per-connection writer thread and the slow-consumer disconnect policy, plus a `verify.sh` script. (not read: failed)
- [Lesson 77 working demo video](https://www.youtube.com/watch?v=hZnUFFG37B4) — A recorded run showing a stalled client being disconnected while heap use stays flat. (not read: failed)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [ArrayBlockingQueue](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/ArrayBlockingQueue.html) — Fixed-capacity Java queue; non-blocking `offer()` reports when a connection's buffer is full. · area: utilities
- [Java virtual threads](https://openjdk.org/jeps/444) — Lightweight threads (`Thread.ofVirtual()`) that make one writer thread per connection affordable. · area: runtime
- [OpenJDK (Java 21)](https://openjdk.org) — Java runtime; the lessons run with Java 21 and the `--enable-preview` flag. · area: runtime
- [Apache Maven](https://maven.apache.org) — Java build tool; the lesson builds and runs modules with `mvn`. · area: build-tooling
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra
- [JMX (Java Management Extensions)](https://docs.oracle.com/javase/tutorial/jmx/) — JVM monitoring interface used to expose the lesson's metrics. · area: observability
- [H3](https://h3geo.org) — Hexagonal geospatial index mentioned in the next-lesson preview. · area: utilities

## Worth learning next

- Backpressure in Node.js WebSocket servers (`ws` `bufferedAmount`, stream `highWaterMark`).
- KafkaJS consumer pause/resume for downstream backpressure.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-77-the-slow-consumer-problem
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ecece39306cca)
