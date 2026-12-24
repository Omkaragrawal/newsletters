---
title: "Kafka vs RabbitMQ vs SQS"
source: "AlgoMaster Newsletter"
date: 2026-07-02
topic: kafka-messaging
tags: [kafka, rabbitmq, sqs, message-queues, event-streaming]
link: "https://blog.algomaster.io/p/kafka-vs-rabbitmq-vs-sqs"
gmail_thread: "19f20e2673d6b6ac"
---

## Summary

A side-by-side comparison of the three most common messaging systems for asynchronous backends, starting from the point that they are not interchangeable queues but three different models. Kafka is a distributed append-only log read by offset, RabbitMQ is a routing broker that pushes messages and deletes them on ack, and SQS is a fully managed polled queue with visibility timeouts. Each gets its internals, strengths, weaknesses and a "choose it when" rule, and the post ends with the common pattern of using Kafka as an event backbone that feeds RabbitMQ or SQS task queues.

## Key takeaways

- Pick by model, not by brand: choose Kafka when events are a long-lived, replayable stream read by many teams; RabbitMQ when the problem is routing each message to the right worker quickly; SQS when you are on AWS and want a reliable queue with almost no operations.
- Kafka keeps messages until retention expires, so each consumer group gets an independent, replayable view; within a group one partition goes to one consumer, so partitions cap parallelism, and ordering holds only per partition key.
- Kafka's speed comes from sequential disk appends, page-cache reads, batching and compression; its costs are heavy operations (brokers, partitions, rebalancing, KRaft), no per-message routing, and no native priority or per-message delay.
- RabbitMQ routes through exchanges (direct, topic patterns like `order.*`, fanout, headers) and supports priority queues, per-message TTL and delayed delivery via a plugin, but it has no replay and its throughput drops when queues grow deep, since it is tuned for near-empty queues (tens of thousands of messages per second per node).
- SQS hides a received message for the visibility timeout and redelivers it if the consumer doesn't delete it; after N failures it goes to a dead-letter queue. Standard queues are at-least-once with best-effort order; FIFO queues order per message group and deduplicate at lower throughput.
- SQS limits to design around: AWS-only, 14-day maximum retention, no replay, 256 KB messages, no built-in fan-out (pair with SNS).
- A mature setup often uses Kafka for durable, high-volume events and a bridge service that forwards selected events to RabbitMQ or SQS for short-lived work items.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed append-only log for high-throughput, replayable event streams · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker with exchange-based routing, push delivery, priorities and TTLs; speaks AMQP, MQTT and STOMP · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Fully managed message queue with standard and FIFO types, visibility timeouts and DLQs · area: messaging-queues
- [Amazon SNS](https://aws.amazon.com/sns/) — Managed pub/sub used with SQS for fan-out · area: messaging-queues
- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Stream-processing library for Kafka · area: messaging-queues
- [ksqlDB](https://github.com/confluentinc/ksql) — SQL engine for stream processing on Kafka · area: messaging-queues
- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Framework for moving data between Kafka and other systems · area: messaging-queues

## Worth learning next

- Idempotent consumers and deduplication for at-least-once delivery in Kafka and SQS (Node.js consumers that survive redelivery).
- Partition-key design in Kafka for ordering versus parallelism, and how consumer-group rebalancing affects in-flight work.

## Source

- Issue on the web: https://blog.algomaster.io/p/kafka-vs-rabbitmq-vs-sqs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f20e2673d6b6ac)
