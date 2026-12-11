---
title: "Lesson 77: The Slow Consumer Problem"
source: "Hands On Kafka"
date: 2026-11-18
topic: kafka-messaging
tags: [backpressure, websockets, kafka, bounded-queues]
link: "https://handsonkafka.substack.com/p/lesson-77-the-slow-consumer-problem"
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

## Worth learning next

- Backpressure in Node.js WebSocket servers (`ws` `bufferedAmount`, stream `highWaterMark`).
- KafkaJS consumer pause/resume for downstream backpressure.
