---
title: "6 Service Communication Patterns Every System Designer Should Know"
source: "System Design Nuggets"
date: 2026-09-17
topic: system-design
tags: [microservices, message-queues, webhooks, circuit-breaker, idempotency, retries]
link: "https://designgurus.substack.com/p/6-ways-data-moves-between-services"
gmail_thread: "1a0b0057c15e2a12"
---

## Summary

How data moves between services decides latency, coupling, resilience and consistency as much as the choice of database. The guide covers six patterns, each with its mechanism, when it wins, its trade-offs and how to present it in an interview; the email includes synchronous REST, asynchronous message queues and the start of webhooks, with the remaining patterns on the web.

## Key takeaways

- Use synchronous REST only when the caller cannot continue without the answer (checkout confirming inventory, verifying a token); in a chain of calls the slowest service sets latency and any outage breaks the chain.
- Pair every REST call with a timeout (for example about 2 seconds within the latency budget) and a circuit breaker (for example opening at 50% failures over 60 seconds) so a slow dependency cannot exhaust the caller's threads or connection pool.
- Naive retries amplify overload into a thundering herd; use exponential backoff with jitter.
- Queues (SQS, RabbitMQ) fit work that can finish after the response and producers faster than consumers: a flash sale taking 10,000 orders a minute can be drained by fulfilment at 1,000 a minute, and a 30-minute consumer outage loses nothing.
- At-least-once delivery means consumers must be idempotent; cap retries and route poison messages to a dead-letter queue, and alert on DLQ depth.
- Queues give best-effort ordering; use FIFO queues or sequence numbers when per-user order matters.
- Webhooks invert polling: the provider calls a URL the consumer registered when an event happens.

## Links

- [6 Service Communication Patterns Every System Designer Should Know](https://designgurus.substack.com/p/6-ways-data-moves-between-services) — The full guide; the email stops partway through webhooks, and the remaining patterns are on the web. (not read: from issue text)

## Packages and tools

- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed queue with visibility timeouts, dead-letter queues and FIFO queues for ordering. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker for point-to-point queues. · area: messaging-queues
- [Apache ActiveMQ](https://activemq.apache.org/) — Message broker named as a queue implementation. · area: messaging-queues

## Worth learning next

- Circuit breakers and timeouts in Node.js (opossum, AbortSignal.timeout)
- Idempotency keys and DLQ handling for SQS consumers
- Webhook delivery: signing, retries and replay protection

## Source

- Issue on the web: https://designgurus.substack.com/p/6-ways-data-moves-between-services
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b0057c15e2a12)
