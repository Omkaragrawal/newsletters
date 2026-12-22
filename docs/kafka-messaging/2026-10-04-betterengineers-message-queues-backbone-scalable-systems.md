---
title: "Message Queues: The Backbone of Every Scalable System"
source: "Better Engineering"
date: 2026-10-04
topic: kafka-messaging
tags: [message-queues, kafka, rabbitmq, sqs, idempotency, dead-letter-queue]
link: "https://betterengineers.substack.com/p/message-queues-the-backbone-of-every"
gmail_thread: "1a105cf19e52a66b"
---

## Summary

A complete primer on message queues for backend engineers: what async processing buys you, the core features (persistence, routing, delivery guarantees, dead letter queues, backpressure), when not to use a queue, a Kafka vs RabbitMQ vs SQS comparison, and what interviewers expect at each level from L3 to staff.

## Key takeaways

- Keep only what the user needs on the synchronous path (charge the card, confirm the order) and publish an `OrderPlaced` event for email, inventory, warehouse, analytics and recommendations.
- Queues give horizontal scaling (add consumers, producers unchanged), fault tolerance (messages wait while a consumer is down for hours) and spike absorption (queue depth grows, consumers drain at a steady rate).
- Most systems run at-least-once delivery with idempotent consumers: on a duplicate "charge order 123", find the existing payment id and skip. Kafka offers exactly-once via transactions, at a performance cost.
- Route messages that exceed the retry limit to a dead letter queue with an alert, so poison pills do not halt the consumer; replay from the DLQ after the fix.
- Do not use a queue when the user needs the downstream result now, when you need an all-or-nothing transaction, or for plain queries.
- Kafka: distributed log, replay by offset, ordering per partition, millions/s, heavy ops. RabbitMQ: routing via exchanges, messages gone once consumed. SQS: fully managed, 4-day default and 14-day max retention, no replay.
- Senior and staff signals: consumer group design (shared group competes, separate groups each get every message), partition design vs ordering, consumer lag as a health indicator, the transactional outbox and event schema evolution.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed log for event streaming with replay and per-partition ordering. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — AMQP broker with direct, topic, fanout and header exchanges. · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed queue service with standard and FIFO queues. · area: messaging-queues

## Worth learning next

- Transactional outbox with PostgreSQL and KafkaJS
- Consumer lag monitoring and alerting for Kafka consumer groups

## Source

- Issue on the web: https://betterengineers.substack.com/p/message-queues-the-backbone-of-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a105cf19e52a66b)
