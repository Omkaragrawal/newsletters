---
title: "Lesson 81: Implementing the \"Smart Consumer\""
source: "Hands On Kafka"
date: 2026-12-02
topic: kafka-messaging
tags: [kafka, backpressure, consumer, rebalancing, websockets]
link: "https://handsonkafka.substack.com/p/lesson-81-implementing-the-smart"
gmail_thread: "1a23505084b12a3e"
---

## Summary

Part of a course building an Uber-like system on Kafka, this lesson consolidates five earlier flow-control pieces (decoupled dispatch, bounded per-connection buffers, congestion detection, hysteresis pause/resume, rebalance-safe pause reapplication) into one `SmartMatchingConsumer` class. The point is that duplicated configuration across separately wired classes caused silent metric drift, and encapsulating everything behind a narrow API makes that bug structurally impossible.

## Key takeaways

- Duplicated constants (e.g. queue capacity defined in several classes) produce "no exception, just wrong data": congestion percentages computed against the wrong capacity.
- The consumer loop: poll, put records into a bounded `ArrayBlockingQueue`, `commitSync` after processing, then check buffer fill and pause/resume.
- Hysteresis: pause partitions at 80% queue fill, resume only below 20%, tracking desired vs actual pause state to avoid flapping.
- Kafka forgets pause state on rebalance, so the `ConsumerRebalanceListener` re-pauses newly assigned partitions in `onPartitionsAssigned` and commits in `onPartitionsRevoked`.
- A dispatcher pool of virtual threads drains the queue and fans out to WebSocket sessions, skipping disconnected ones.
- Expose read-only getters (queue depth, paused, rebalance count, records consumed) rather than mutable atomics, and alert on sustained queue growth, prolonged pause, and rebalance spikes.

## Links

- [Lesson 81 source code](https://github.com/sysdr/uber-lite-p/tree/main/lesson81/lesson-81-smart-consumer) — The course repository folder with the SmartMatchingConsumer class, its tests and the scripts to run the demo. (not read: failed)
- [Lesson 81 demo video](https://www.youtube.com/watch?v=ruWQ1ZYZah0) — A short video for Lesson 81 that folds bounded queues, congestion detection, hysteresis-based pause/resume, dispatcher threads and rebalance safety into one SmartMatchingConsumer, with a single source for its thresholds and read-only metrics getters.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — The broker and Java consumer client whose pause, resume and rebalance hooks the smart consumer wraps · area: messaging-queues
- [Java 21](https://openjdk.org/projects/jdk/21/) — The Java release used for the course, including virtual threads for dispatch · area: runtime
- [Maven](https://maven.apache.org) — Builds the project and runs its tests · area: build-tooling
- [Docker Compose](https://docs.docker.com/compose/) — Starts the local Kafka cluster for the demo · area: devops-infra
- [H3](https://h3geo.org) — Uber's hexagonal geospatial index, used to key driver and rider locations · area: utilities

## Worth learning next

- Implementing the same pause/resume backpressure with KafkaJS in Node.js (`consumer.pause`/`resume` and the `GROUP_JOIN` event).
- Cooperative-sticky rebalancing and how it changes pause/commit handling.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-81-implementing-the-smart
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23505084b12a3e)
