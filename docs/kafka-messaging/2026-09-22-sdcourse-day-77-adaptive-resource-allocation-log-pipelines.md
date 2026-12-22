---
title: "Day 77: Adaptive Resource Allocation for Log Processing Pipelines"
source: "sdcourse (System Design Course with Java)"
date: 2026-09-22
topic: kafka-messaging
tags: [kafka, autoscaling, consumer-lag, backpressure, control-loops]
link: "https://sdcourse.substack.com/p/day-77-adaptive-resource-allocation-acd"
gmail_thread: "1a0c862e395c50ed"
---

## Summary

A hands-on lesson in a Java/Spring system design course: build a resource allocator that watches Kafka consumer lag, JVM heap and CPU across a log-consumer fleet, computes a target concurrency each scrape, and pushes it over Redis to consumers that resize their thread pools and listener concurrency at runtime, with every decision audited in PostgreSQL and metrics in Prometheus/Grafana. The free part covers the goals and five design points; the code walkthrough is for subscribers.

## Key takeaways

- Fixed consumer pools cost you twice: sized for peak they waste compute most of the day, sized for average every spike becomes lag and a page.
- Drive scaling from a smoothed signal (EWMA of lag growth rate, not raw lag) with a cooldown (30 s by default) to avoid scale-up/scale-down flapping, at the cost of reacting a bit later.
- Push decisions with Redis Pub/Sub for near-simultaneous delivery, but because pub/sub is at-most-once also store the current target in a Redis key read at startup and on a 60 s reconciliation poll, so a missed message self-heals.
- When resizing a live pool, raise max before lowering core and never shrink more than 50% in one step, to avoid rejecting in-flight work and to cap the blast radius of a bad decision.
- Kafka listener concurrency is capped by partition count (12 partitions, 12 consumers max), while the processing thread pool can go wider for I/O-bound work; scale them as separate knobs and log which one moved.
- Scale-up needs its own circuit breaker: check heap (over 80%) before honouring a scale-up, or the fleet scales itself into out-of-memory during a sustained spike.

## Links

- [Day 77: Adaptive Resource Allocation for Log Processing Pipelines](https://sdcourse.substack.com/p/day-77-adaptive-resource-allocation-acd) — The lesson itself; the email stops partway through the design deep dive (not read: from issue text).

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Log source whose consumer lag drives the scaling decisions · area: messaging-queues
- [Redis](https://redis.io/) — Pub/Sub control channel plus a key holding the current target · area: databases-orms
- [Micrometer](https://micrometer.io/) — JVM metrics facade exporting to Prometheus on both allocator and consumers · area: observability
- [Prometheus](https://prometheus.io/) — Scrapes lag, heap and CPU metrics feeding the control loop · area: observability
- [Grafana](https://grafana.com/) — Dashboards for watching the feedback loop · area: observability
- [Spring ThreadPoolTaskExecutor](https://docs.spring.io/spring-framework/reference/integration/scheduling.html) — Pool that can be resized at runtime with setCorePoolSize and setMaxPoolSize · area: runtime

## Worth learning next

- The same control loop for KafkaJS consumers in Node.js: partition-bound concurrency vs a worker pool for I/O work.
- How Kubernetes HPA and KEDA scale consumers on Kafka lag, with stabilisation windows.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-77-adaptive-resource-allocation-acd
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c862e395c50ed)
