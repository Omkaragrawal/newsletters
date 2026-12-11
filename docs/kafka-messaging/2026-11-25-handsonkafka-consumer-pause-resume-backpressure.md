---
title: "Lesson 79: Pause/Resume Logic"
source: "Hands On Kafka"
date: 2026-11-25
topic: kafka-messaging
tags: [kafka, backpressure, consumer, flow-control, websockets]
link: "https://handsonkafka.substack.com/p/lesson-79-pauseresume-logic"
---

## Summary

This lesson completes a Kafka-to-WebSocket backpressure chain by stopping ingestion at the source under sustained pressure: `consumer.pause()` on the assigned partitions until the dispatch queue drains, so Kafka's durable log holds the backlog instead of in-process buffers. It shows why the naive approach, a separate flow-controller thread calling pause/resume, breaks under exactly the load it is meant to handle. The fix is single-thread ownership of the consumer plus a hysteresis band.

## Key takeaways

- KafkaConsumer is not thread-safe: calling `pause()`/`resume()` from a thread other than the poll thread corrupts state and often surfaces as ConcurrentModificationException under sustained load.
- Other threads only write a thread-safe signal (an AtomicBoolean); the poll loop reads it and is the only caller of any consumer method.
- Use a hysteresis band (pause at 80% queue occupancy, resume at 20%) instead of one threshold, to avoid pause/resume flapping when bursty traffic oscillates around it.
- Prefer `pause()` to simply not calling `poll()`: poll keeps running, so heartbeats, group membership and `max.poll.interval.ms` stay healthy while paused partitions return no records.
- Monitor paused-partition count, pause/resume transition rate (high means the band is too narrow), dispatch queue depth plateauing near the threshold, and heartbeat rate staying steady during pauses.

## Worth learning next

- Equivalent pause/resume backpressure in KafkaJS (`consumer.pause`/`resume`) for Node.js consumers.
- Kafka consumer liveness settings: `max.poll.interval.ms`, `session.timeout.ms` and heartbeat threads.
