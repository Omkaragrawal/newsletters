---
title: "Pub-Sub vs Request-Response: Which Architecture Should Your Microservices Use?"
source: "Better Engineering from Better Engineers"
date: 2026-09-30
topic: kafka-messaging
tags: [pub-sub, microservices, kafka, rabbitmq, outbox-pattern]
link: "https://betterengineers.substack.com/p/pub-sub-vs-request-response-which"
gmail_thread: "1a0efb189257dcd0"
---

## Summary

Compares synchronous request-response with publish-subscribe for microservices using an order flow that touches inventory, payment, notifications, analytics and recommendations. Direct calls cause temporal coupling, added latency, cascading failures and a producer that must know every consumer. Pub-sub gives loose coupling, fault isolation, independent scaling and an event log, but brings eventual consistency, harder debugging, cross-partition ordering issues and broker operations. It recommends a hybrid (sync for payment, async for everything after confirmation), compares Kafka and RabbitMQ, and ends with the transactional outbox pattern.

## Key takeaways

- Keep calls synchronous only when the caller needs an immediate, consistent answer (payment approved or declined); publish an event for everything that can happen after.
- A downstream service that has nothing to do with the user's outcome (analytics) should never be in the critical path.
- Write the business row and the event row in the same local transaction (outbox), then publish from a separate relay with retries; this avoids two-phase commit and lost events.
- Kafka orders only within a partition; pick partition keys (such as order ID) so related events stay ordered, and make consumers handle out-of-order delivery.
- Monitor consumer lag, use dead-letter queues and make consumers idempotent; a slow consumer falls behind silently.
- Kafka for event streaming, replay and many independent consumer groups; RabbitMQ for task queues, complex routing and messages deleted after processing.
- Put correlation IDs in every event and use distributed tracing, or debugging fan-out becomes guesswork.

## Links

- [Pub-Sub vs Request-Response](https://betterengineers.substack.com/p/pub-sub-vs-request-response-which) — the post itself.
- [How to Design a Distributed Messaging Queue](https://betterengineers.substack.com/p/how-to-design-a-distributed-messaging) — the author's earlier queue design post (not read: from issue text).
- [How to Design a Payment Service](https://betterengineers.substack.com/p/how-to-design-a-payment-service) — Stripe-style payment system design (not read: from issue text).
- [System Design of Rate Limiter](https://betterengineers.substack.com/p/system-design-of-rate-limiter) — rate limiter design (not read: from issue text).
- [Distributed Task Scheduler](https://betterengineers.substack.com/p/system-design-the-distributed-task) — scheduler design (not read: from issue text).

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed log for event streaming with retention and replay. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker for work queues and flexible routing. · area: messaging-queues

## Worth learning next

- Implementing an outbox relay with Debezium CDC instead of polling.
- Saga orchestration vs choreography for multi-step transactions.

## Source

- Issue on the web: https://betterengineers.substack.com/p/pub-sub-vs-request-response-which
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0efb189257dcd0)
