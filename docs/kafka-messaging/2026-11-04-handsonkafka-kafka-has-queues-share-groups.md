---
title: "Kafka Has Queues Now. Here's When to Use Them"
source: "Hands On Kafka"
date: 2026-11-04
topic: kafka-messaging
tags: [kafka, consumer-groups, queues, retries, message-queues]
link: "https://handsonkafka.substack.com/p/kafka-has-queues-now-heres-when-to"
---

## Summary

Explains Kafka share groups (KIP-932, production-ready in Kafka 4.2), which let Kafka act as a job queue. The deciding question is whether per-key ordering matters: if it does, keep consumer groups; if jobs are independent, share groups allow many consumers per partition with per-record acknowledgement. The post includes a Java KafkaShareConsumer example that separates retryable failures from permanent ones.

## Key takeaways

- Consumer groups: at most one consumer per partition, offset commits, ordering per partition, and a slow record blocks the partition. Share groups: many consumers per partition, per-record acks, no ordering, scale beyond partition count.
- Records are handed out under an acquisition lock (default 30 s, group.share.record.lock.duration.ms); if not acknowledged in time they return to the pool, and a delivery-count limit stops poison records looping forever.
- With share.acknowledgement.mode=explicit every record must be acknowledged before the next poll; use RELEASE for transient failures (timeouts, dependency down) and REJECT for permanent ones (corrupt data).
- RENEW (Kafka 4.2) extends a lock for legitimately long jobs; dead-letter queues for rejected records arrive in Kafka 4.4 (KIP-1191).
- Not a fit for ordered streams, exactly-once transactional pipelines, or fan-out to many services (each service still needs its own consumer group).

## Worth learning next

- Check share group support in KafkaJS or the Confluent Node.js client before planning a migration from SQS/RabbitMQ.
- Benchmark a share-group worker pool against a consumer group for a notification-sending workload.
