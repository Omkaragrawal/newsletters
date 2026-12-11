---
title: "Lesson 81: Implementing the \"Smart Consumer\""
source: "Hands On Kafka"
date: 2026-12-02
topic: kafka-messaging
tags: [kafka, backpressure, consumer, rebalancing, websockets]
link: "https://handsonkafka.substack.com/p/lesson-81-implementing-the-smart"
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

## Worth learning next

- Implementing the same pause/resume backpressure with KafkaJS in Node.js (`consumer.pause`/`resume` and the `GROUP_JOIN` event).
- Cooperative-sticky rebalancing and how it changes pause/commit handling.
