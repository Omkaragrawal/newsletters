---
title: "Beyond Kafka and RabbitMQ: 8 Messaging Models for Backend Systems"
source: "System Design Nuggets"
date: 2026-11-06
topic: kafka-messaging
tags: [queues, pub-sub, kafka, at-least-once, idempotency]
link: "https://designgurus.substack.com/p/8-message-queue-types-every-backend"
---

## Summary

A guide to the different machines hiding behind the words "message queue": they differ in whether messages are deleted or retained, delivered to one worker or every subscriber, and how ordering works. It covers the core vocabulary (acks, delivery guarantees, ordering scope, retention) and then works through point-to-point work queues, pub/sub topics, partitioned commit logs and priority queues with strengths, costs and example brokers. The email covers the first four of eight types; the rest continue on the web.

## Key takeaways

- Queues buy temporal decoupling (consumer can be down), load levelling (absorb bursts) and fan-out.
- At-least-once is the usual default, so consumers must be idempotent; "exactly-once" holds only inside bounded systems (Kafka transactions, dedup), end to end it is at-least-once plus idempotency.
- Ordering is per partition/queue/message group, never global by default.
- Work queues (SQS, RabbitMQ queues, Sidekiq/Celery, Redis lists): each message to one competing consumer, deleted after ack; easy scaling and retries, but no replay and weak ordering.
- Pub/sub (SNS to SQS fan-out, Google Pub/Sub, RabbitMQ fanout, Azure topics): each subscription gets a copy, consumers compete within a subscription; new consumers need no producer changes.
- Log-based streams (Kafka, Redpanda, Pulsar, Kinesis, Redis Streams): retained, replayable, offsets owned by consumers; parallelism capped by partitions, a poison message blocks its partition without retry topics, and there is no per-message ack or native delay/priority.
- Priority queues risk starving low priorities; separate queues per priority with weighted workers is the common, more scalable pattern.

## Worth learning next

- Retry topics and dead-letter topics for poison messages in Kafka consumers written with KafkaJS.
- Choosing between SQS, SNS+SQS and Kafka on AWS for webhook processing pipelines.
