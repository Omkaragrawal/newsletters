---
title: "Lesson 79: Pause/Resume Logic"
source: "Hands On Kafka"
date: 2026-11-25
topic: kafka-messaging
tags: [kafka, backpressure, consumer, flow-control, websockets]
link: "https://handsonkafka.substack.com/p/lesson-79-pauseresume-logic"
gmail_thread: "1a210f976169b80e"
---

## Summary

This lesson completes a Kafka-to-WebSocket backpressure chain by stopping ingestion at the source under sustained pressure: `consumer.pause()` on the assigned partitions until the dispatch queue drains, so Kafka's durable log holds the backlog instead of in-process buffers. It shows why the naive approach, a separate flow-controller thread calling pause/resume, breaks under exactly the load it is meant to handle. The fix is single-thread ownership of the consumer plus a hysteresis band.

## Key takeaways

- KafkaConsumer is not thread-safe: calling `pause()`/`resume()` from a thread other than the poll thread corrupts state and often surfaces as ConcurrentModificationException under sustained load.
- Other threads only write a thread-safe signal (an AtomicBoolean); the poll loop reads it and is the only caller of any consumer method.
- Use a hysteresis band (pause at 80% queue occupancy, resume at 20%) instead of one threshold, to avoid pause/resume flapping when bursty traffic oscillates around it.
- Prefer `pause()` to simply not calling `poll()`: poll keeps running, so heartbeats, group membership and `max.poll.interval.ms` stay healthy while paused partitions return no records.
- Monitor paused-partition count, pause/resume transition rate (high means the band is too narrow), dispatch queue depth plateauing near the threshold, and heartbeat rate staying steady during pauses.

## Links

- [Lesson 79 Uber-Lite source code](https://github.com/sysdr/uber-lite-p/tree/main/lesson79/uber-lite-lesson79) — The lesson's companion project, with the poll-loop-owned pause/resume logic, the `AtomicBoolean` congestion signal and the hysteresis thresholds, plus a `verify.sh` script. (not read: failed)
- [Lesson 79 working demo video](https://www.youtube.com/watch?v=GsAzLMvQR7A) — A recorded run showing partitions pausing under load and resuming once the dispatch queue drains. (not read: failed)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [KafkaConsumer](https://kafka.apache.org/documentation/#consumerapi) — Kafka's Java consumer; `pause()` and `resume()` stop and restart fetching for assigned partitions while `poll()` keeps the group membership alive. · area: messaging-queues
- [AtomicBoolean](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/atomic/AtomicBoolean.html) — Thread-safe flag other threads set so only the poll loop touches the consumer. · area: utilities
- [Kafka CLI tools](https://kafka.apache.org/documentation/#basic_ops) — `kafka-topics` is used in the lesson's verification steps. · area: cli-terminal
- [OpenJDK (Java 21)](https://openjdk.org) — Java runtime; the lessons run with Java 21 and the `--enable-preview` flag. · area: runtime
- [Apache Maven](https://maven.apache.org) — Java build tool; the lesson builds and runs modules with `mvn`. · area: build-tooling
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra
- [Docker Compose](https://docs.docker.com/compose/) — Multi-container definitions used to start the local lab environment. · area: devops-infra
- [JMX (Java Management Extensions)](https://docs.oracle.com/javase/tutorial/jmx/) — JVM monitoring interface used to expose the lesson's metrics. · area: observability

## Worth learning next

- Equivalent pause/resume backpressure in KafkaJS (`consumer.pause`/`resume`) for Node.js consumers.
- Kafka consumer liveness settings: `max.poll.interval.ms`, `session.timeout.ms` and heartbeat threads.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-79-pauseresume-logic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a210f976169b80e)
