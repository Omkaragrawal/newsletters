---
title: "Beyond Kafka and RabbitMQ: 8 Messaging Models for Backend Systems"
source: "System Design Nuggets"
date: 2026-11-06
topic: kafka-messaging
tags: [queues, pub-sub, kafka, at-least-once, idempotency]
link: "https://designgurus.substack.com/p/8-message-queue-types-every-backend"
gmail_thread: "1a1b1b2327f04fb7"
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

## Links

- [Beyond Kafka and RabbitMQ: 8 Messaging Models for Backend Systems](https://designgurus.substack.com/p/8-message-queue-types-every-backend) — The post itself. The free part defines acks, delivery guarantees, ordering scope and retention, then covers work queues, pub/sub topics, partitioned commit logs and priority queues; the last four models are for paid subscribers, and the post cites no outside sources.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed, partitioned commit log for event streaming; named as the main log-based stream, plus transactions and consumer groups for fan-out · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker; cited for work queues, topic and fanout exchanges, and limited priority-queue support · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — AWS managed queue service; example of a point-to-point work queue and a fan-out target behind SNS · area: messaging-queues
- [Amazon SNS](https://aws.amazon.com/sns/) — AWS managed pub/sub notification service, often fanned out into SQS queues · area: messaging-queues
- [Azure Service Bus](https://azure.microsoft.com/en-us/products/service-bus) — Azure managed broker with queues and topics; example of both work queues and pub/sub · area: messaging-queues
- [Google Cloud Pub/Sub](https://cloud.google.com/pubsub) — Google's managed publish-subscribe service; example of topic-based fan-out · area: messaging-queues
- [Celery](https://github.com/celery/celery) — Python distributed task queue; example of a job-style work queue · area: messaging-queues
- [Sidekiq](https://github.com/sidekiq/sidekiq) — Ruby background job processor backed by Redis; example of a job-style work queue · area: messaging-queues
- [Redis](https://redis.io/) — In-memory data structure store; its lists act as simple work queues and Redis Streams as a small-scale in-memory log · area: databases-orms
- [Redpanda](https://www.redpanda.com/) — Kafka-compatible streaming platform; listed as a log-based stream · area: messaging-queues
- [Apache Pulsar](https://pulsar.apache.org/) — Distributed messaging and streaming platform; listed as a log-based stream · area: messaging-queues
- [Amazon Kinesis](https://aws.amazon.com/kinesis/) — AWS managed data streaming service; listed as a log-based stream · area: messaging-queues
- [Azure Event Hubs](https://azure.microsoft.com/en-us/products/event-hubs) — Azure managed event ingestion service; listed as a log-based stream · area: messaging-queues

## Worth learning next

- Retry topics and dead-letter topics for poison messages in Kafka consumers written with KafkaJS.
- Choosing between SQS, SNS+SQS and Kafka on AWS for webhook processing pipelines.

## Source

- Issue on the web: https://designgurus.substack.com/p/8-message-queue-types-every-backend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b1b2327f04fb7)
