---
title: "Day 16: Batching & Throughput Optimization"
source: "Hands On Kafka"
date: 2026-10-01
topic: kafka-messaging
tags: [kafka, producer-tuning, throughput, batching]
link: "https://handsonkafka.substack.com/p/day-16-batching-and-throughput-optimization-61b"
gmail_thread: "1a0f69b6e4cc85ec"
---

## Summary

Day 16 of the Kafka Mastery course (Java and Spring Boot edition, producer reliability and performance module) tunes producer batching for the course's StreamSocial project. Free preview only: the email lists the lesson plan, which makes `batch.size`, `linger.ms` and `buffer.memory` explicit, explains why a small linger costs less latency than it seems, and runs a concurrent benchmark sweep to find the throughput/latency knee.

## Key takeaways

- The producer knobs that trade latency for throughput are `batch.size`, `linger.ms` and `buffer.memory`; tune them together against a target, not one at a time.
- The lesson's claim is that `linger.ms=10` costs far less end-to-end latency than its value suggests, because batches under load fill before the linger timer fires.
- Find the knee empirically with a concurrent benchmark sweep instead of copying settings.

## Worth learning next

- Tuning batching and compression in KafkaJS producers for a Node.js service

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-16-batching-and-throughput-optimization-61b
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f69b6e4cc85ec)
