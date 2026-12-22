---
title: "Message Queue vs. Event Bus vs. Broker: A System Design Interview Guide"
source: "System Design Nuggets"
date: 2026-09-21
topic: kafka-messaging
tags: [message-queues, pub-sub, dead-letter-queue, delivery-semantics, system-design-interview]
link: "https://designgurus.substack.com/p/message-queue-vs-event-bus-vs-broker"
gmail_thread: "1a0c22782b966e71"
---

## Summary

The post separates three terms that are often mixed up: a message queue (point-to-point, each message goes to exactly one consumer), an event bus (broadcast, every subscriber gets its own copy) and a message broker (the server, such as RabbitMQ, Kafka or ActiveMQ, that implements one or both). The email covers the core distinction and the message queue part in depth (mechanism, dead-letter queues, delivery semantics) and is cut off before the event bus and decision framework sections.

## Key takeaways

- Picking the wrong model causes specific bugs: a queue where you needed broadcast makes consumers miss events; a bus where you needed a queue makes several consumers process the same order.
- Kafka is a broker that mainly implements a log-based streaming model; calling it "a queue" or "an event bus" are both incomplete.
- In a queue, a delivered message is marked in-flight under a visibility timeout and deleted only on ack; a consumer that crashes before acking lets the timeout expire and the message is redelivered, which is why at-least-once delivery needs idempotent consumers.
- Move a message to a dead-letter queue after 3-5 failed attempts so one poison message cannot block the queue, and alert on DLQ depth, which signals a systematic processing failure.
- At-most-once fits loss-tolerant data like metrics; at-least-once is the default for most work; exactly-once is possible only in narrow contexts such as Kafka transactions and costs throughput and complexity.

## Links

- [Message Queue vs. Event Bus vs. Broker](https://designgurus.substack.com/p/message-queue-vs-event-bus-vs-broker) — The post itself; the email stops partway through the message queue section (not read: from issue text).

## Packages and tools

- [RabbitMQ](https://www.rabbitmq.com/) — Message broker supporting both queues and pub/sub exchanges · area: messaging-queues
- [Apache Kafka](https://kafka.apache.org/) — Log-based event streaming broker with exactly-once semantics inside transactions · area: messaging-queues
- [Apache ActiveMQ](https://activemq.apache.org/) — JMS message broker named as a third distinct product · area: messaging-queues

## Worth learning next

- Build an SQS or RabbitMQ worker in Node.js with a DLQ, redrive policy and an idempotency key table.
- Compare Kafka consumer groups (queue-like) with multiple groups on one topic (bus-like).

## Source

- Issue on the web: https://designgurus.substack.com/p/message-queue-vs-event-bus-vs-broker
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c22782b966e71)
