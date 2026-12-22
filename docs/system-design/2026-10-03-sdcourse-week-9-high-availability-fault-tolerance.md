---
title: "Week 9: High Availability and Fault Tolerance"
source: "System Design Course"
date: 2026-10-03
topic: system-design
tags: [high-availability, circuit-breaker, backpressure, failover, deduplication]
link: "https://sdcourse.substack.com/p/week-9-high-availability-n-fault"
gmail_thread: "1a1007690ca53c39"
---

## Summary

The week 9 recap of the Java system design course builds one Spring Boot ingest pipeline for a log platform where every event passes through backpressure, leader election, multi-region deduplication, circuit-guarded persistence and optional Kafka publishing before it is accepted, plus a chaos orchestrator that proves recovery. Free preview only: the email covers what was built and the design of each layer.

## Key takeaways

- Treat availability as layered controls on the request path, not a failover script bolted onto a happy path; failures are cascades (expired heartbeats, lag spikes, retry amplification, a breaker that opens too late).
- Put backpressure first: a rate limiter (1000 permits/s, 100 ms timeout) adapted by lag (healthy, degraded, critical) returns HTTP 429 early instead of letting memory grow unbounded.
- Active-passive leadership with epoch fencing (Curator LeaderLatch on ZooKeeper): standbys buffer without processing so there are no split-brain writes, and a promoted leader bumps the epoch before it starts processing.
- Multi-region replication without double counting: a Bloom filter in front of exact `setIfAbsent` keys on (region, event id), plus a watermark reorder buffer for late arrivals.
- When the Postgres circuit breaker opens, spill writes into a bounded 500-event buffer drained every 20 s, so ingest returns accepted/buffered instead of 500s; give the Redis cache its own breaker.

## Packages and tools

- [Resilience4j](https://resilience4j.readme.io/) — JVM fault-tolerance library used for the rate limiter, retries and circuit breakers. · area: utilities
- [Apache Curator](https://curator.apache.org/) — ZooKeeper client whose LeaderLatch recipe drives active-passive failover. · area: devops-infra
- [Micrometer](https://micrometer.io/) — Metrics facade exporting pipeline metrics to Prometheus. · area: observability

## Worth learning next

- Circuit breakers with a spill buffer in Node.js (opossum) and when buffering is unsafe
- Bloom filters plus exact keys for idempotent event ingestion

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-9-high-availability-n-fault
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1007690ca53c39)
