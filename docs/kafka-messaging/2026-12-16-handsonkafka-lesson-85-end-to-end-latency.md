---
title: "Lesson 85: End-to-End Latency"
source: "Hands On Kafka"
date: 2026-12-16
topic: kafka-messaging
tags: [latency, clock-skew, websockets, observability, kafka]
link: "https://handsonkafka.substack.com/p/lesson-85-end-to-end-latency"
gmail_thread: "1a27d1e0ca9cea05"
---

## Summary

Part of the "Uber-Lite" course: measuring latency from a Kafka record to a marker painted in a rider's browser. The naive `Date.now() - sourceTs` subtracts two unsynchronised clocks and is wrong in production, so the lesson estimates clock offset with Cristian's algorithm over the existing WebSocket, reports every value with an error bound, and splits the path by clock domain.

## Key takeaways

- Never subtract timestamps from two machines without an offset estimate: phone and server clocks differ by hundreds of ms to seconds, and because skew is a bias, more samples make the wrong number more confident, not more right.
- Cristian's algorithm: client stamps t0, server replies with its time ts, client stamps t1; offset = ts - (t0 + t1)/2 with error bound RTT/2. Run several rounds, keep the minimum-RTT sample and re-sync every 30 s.
- Measure within one process with a monotonic clock (`System.nanoTime()`, `performance.timeOrigin + performance.now()`), never wall-clock `Date.now()`, which NTP can step backwards.
- Report latency as value plus or minus error bound, and alert on negative-latency samples as a canary for code still doing the naive subtraction.
- Throttling with coalesce-to-latest adds almost no per-message latency; its cost is on-screen age (latency plus time since the last update), so measure the two separately.
- Kafka `record.timestamp()` with CreateTime is the producer's clock, another clock domain; `LogAppendTime` moves the stamp to the broker.
- Stamp in `requestAnimationFrame` after the DOM update, and say what browser measurement can't see (display scanout, about 8 to 16 ms at 60 Hz).

## Links

- [Lesson 85: End-to-End Latency](https://handsonkafka.substack.com/p/lesson-85-end-to-end-latency) — The lesson itself: offset-corrected glass-to-glass latency with an error bound, per-segment nanoTime measurement, production metrics table and a verify script that injects +2.5 s and -0.8 s skew.
- [Lesson 85 code (uber-lite-p)](https://github.com/sysdr/uber-lite-p/tree/main/lesson85/lesson-85-end-to-end-latency) — Java 21 server, browser client with hand-rolled STOMP frames, Docker Compose setup and verify.sh for the skew tests. (not read: from issue text)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform; record CreateTime vs LogAppendTime decides whose clock stamps the source. · area: messaging-queues
- [STOMP](https://stomp.github.io/) — Simple text messaging protocol carried over the WebSocket, here also carrying TIME_SYNC frames. · area: http-networking
- [Docker Compose](https://docs.docker.com/compose/) — Runs the lab's local Kafka stack. · area: devops-infra
- [Maven](https://maven.apache.org/) — Java build tool for the lab. · area: build-tooling

## Worth learning next

- Add offset-corrected client latency beacons to a Node.js WebSocket service, with the error bound exported as its own metric.
- Kafka `message.timestamp.type` (CreateTime vs LogAppendTime) and its effect on end-to-end latency dashboards.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-85-end-to-end-latency
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27d1e0ca9cea05)
