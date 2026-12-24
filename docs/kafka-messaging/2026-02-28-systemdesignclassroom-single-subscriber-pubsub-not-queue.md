---
title: "A Single Subscriber Doesn’t Turn Pub/Sub Into a Queue"
source: "System Design Classroom"
date: 2026-02-28
topic: kafka-messaging
tags: [pub-sub, queues, idempotency, at-least-once, event-driven, delivery-semantics]
link: "https://newsletter.systemdesignclassroom.com/p/a-single-subscriber-doesnt-turn-pubsub-into-a-queue"
gmail_thread: "19ca44e8e480c61c"
---

## Summary

Raul Junco settles a team debate about a report flow (API enqueues a job, a worker renders the PDF, the client is notified): is it pub/sub or a work queue? It is a work queue, because the intent is to execute one task once, not to broadcast a fact. The post separates the two patterns by consumption behaviour rather than by tool or by "decoupling", maps commands to queues and events to pub/sub, explains why at-least-once delivery forces idempotent consumers in both, and shows the usual evolution: a queued command whose completion emits an event.

## Key takeaways

- The test: if a second consumer joins, should the work split (work queue) or be duplicated (pub/sub)? Your PDF generation must never run twice, so it is a queue even with one worker.
- Commands ("GenerateReport") go to work queues; events ("ReportGenerated") go to pub/sub. Mature systems use both.
- Decoupling is a side effect of any async messaging, not the definition of pub/sub; pick the pattern by intent first, then the transport (Kafka, SQS, RabbitMQ, Redis).
- Most brokers are at-least-once: a crash or late ack makes the job visible again, so retries buy reliability at the cost of duplicates, and idempotent consumers keep outcomes correct.
- "Exactly-once" inside a broker does not cover external side effects such as emails, payments or API calls; those still need idempotency keys or dedup.
- Typical production failures from blurring the two: double billing, repeated emails, retries with surprising side effects, and work that succeeded but is reported as failed because of ack timing.
- Clean path: enqueue the command, then emit an event after completion so notifications, analytics, auditing and caching can react without coupling to the worker.

## Worth learning next

- Idempotency keys and dedup tables for webhook and payment consumers in Node.js.
- Kafka consumer groups versus topics with many groups: how one platform gives both queue and pub/sub semantics.
- Dead-letter queues and retry policies (backoff, max attempts) for job workers such as BullMQ or SQS.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/a-single-subscriber-doesnt-turn-pubsub-into-a-queue
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ca44e8e480c61c)
