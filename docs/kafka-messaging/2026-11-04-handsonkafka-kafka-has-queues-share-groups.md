---
title: "Kafka Has Queues Now. Here's When to Use Them"
source: "Hands On Kafka"
date: 2026-11-04
topic: kafka-messaging
tags: [kafka, consumer-groups, queues, retries, message-queues]
link: "https://handsonkafka.substack.com/p/kafka-has-queues-now-heres-when-to"
gmail_thread: "1a1a5afbb4970345"
---

## Summary

Explains Kafka share groups (KIP-932, production-ready in Kafka 4.2), which let Kafka act as a job queue. The deciding question is whether per-key ordering matters: if it does, keep consumer groups; if jobs are independent, share groups allow many consumers per partition with per-record acknowledgement. The post includes a Java KafkaShareConsumer example that separates retryable failures from permanent ones.

## Key takeaways

- Consumer groups: at most one consumer per partition, offset commits, ordering per partition, and a slow record blocks the partition. Share groups: many consumers per partition, per-record acks, no ordering, scale beyond partition count.
- Records are handed out under an acquisition lock (default 30 s, group.share.record.lock.duration.ms); if not acknowledged in time they return to the pool, and a delivery-count limit stops poison records looping forever.
- With share.acknowledgement.mode=explicit every record must be acknowledged before the next poll; use RELEASE for transient failures (timeouts, dependency down) and REJECT for permanent ones (corrupt data).
- RENEW (Kafka 4.2) extends a lock for legitimately long jobs; dead-letter queues for rejected records arrive in Kafka 4.4 (KIP-1191).
- Not a fit for ordered streams, exactly-once transactional pipelines, or fan-out to many services (each service still needs its own consumer group).

## Links

- [KafkaShareConsumer Javadoc (4.4)](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaShareConsumer.html) — The 4.4 API reference for the share-group consumer: each record goes to one member under a time-limited acquisition lock (30 seconds by default) that the holder can accept, release, reject or renew; with implicit acknowledgement the next poll or commit acknowledges the batch, while explicit mode requires every record to be acknowledged before the next poll.
- [Apache Kafka 4.2.0 release announcement](https://kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/) — The Apache post for 4.2.0, which declares Kafka Queues (share groups) production-ready and adds the RENEW acknowledgement for longer processing, adaptive batching, fetch limits and lag metrics; it also makes the server-side Streams rebalance protocol generally available and adds Java 25 support.
- [Apache Kafka 4.4.0 release announcement](https://kafka.apache.org/blog/2026/10/22/apache-kafka-4.4.0-release-announcement/) — The Apache post for 4.4.0, which lists dead-letter queue support for share groups among its headline features, alongside transactional Streams state stores and asynchronous bootstrap DNS resolution.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event log; share groups (KIP-932) are production-ready from 4.2 and get dead-letter queues in 4.4 (KIP-1191). · area: messaging-queues
- [KafkaShareConsumer](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaShareConsumer.html) — Kafka Java client class for share groups, with per-record `ACCEPT`, `RELEASE`, `REJECT` and `RENEW` acknowledgements. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com) — Traditional message broker that share groups now overlap with for job queues. · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed queue service compared with Kafka share groups. · area: messaging-queues

## Worth learning next

- Check share group support in KafkaJS or the Confluent Node.js client before planning a migration from SQS/RabbitMQ.
- Benchmark a share-group worker pool against a consumer group for a notification-sending workload.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/kafka-has-queues-now-heres-when-to
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a5afbb4970345)
