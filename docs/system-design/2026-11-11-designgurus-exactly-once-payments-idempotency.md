---
title: "Why Idempotency Keys Aren't Enough: Designing Exactly-Once Payments"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-11
topic: system-design
tags: [idempotency, payments, transactional-outbox, exactly-once, kafka]
link: "https://designgurus.substack.com/p/how-to-prevent-double-charges-3-patterns"
gmail_thread: "1a1cb98c472e6ac7"
---

## Summary

Explains why payment systems need exactly-once semantics and why no single technique delivers it. It walks through the concrete failure scenarios that cause double charges or lost fulfilment, then introduces the three patterns that together prevent them: idempotency keys, consumer-side deduplication and the transactional outbox. The email covers the failure modes and the idempotency-key concept; deeper mechanism detail continues on the web.

## Key takeaways

- True exactly-once delivery is impossible over unreliable networks (two-generals problem); systems aim for exactly-once *semantics*, where the observable effect happens once.
- Four classic failures: lost response followed by client retry, crash between DB write and event publish, redelivered Kafka message after a crash before offset commit, and concurrent identical retries racing past validation.
- Idempotency keys (client-generated, reused on every retry) stop duplicate request processing; the server returns the stored result if the key already completed.
- Deduplication on the consumer side stops duplicate effects from at-least-once message delivery.
- The transactional outbox removes the dual-write problem by writing the event to the same database transaction as the state change.
- The idempotency check must be atomic (e.g. a unique constraint on the key table) or concurrent retries still double-charge.

## Links

- [Why Idempotency Keys Aren't Enough: Designing Exactly-Once Payments](https://designgurus.substack.com/p/how-to-prevent-double-charges-3-patterns) — The post itself. The free part explains why exactly-once delivery is impossible, lists the double-charge failure scenarios and introduces idempotency keys; the deduplication and outbox mechanics are for paid subscribers, and the post cites no outside sources.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed, partitioned commit log for event streaming; used in the scenario where a message is redelivered after a consumer crashes before committing its offset · area: messaging-queues

## Worth learning next

- Implementing an idempotency-key middleware in Node.js backed by a Postgres unique constraint.
- Transactional outbox with Debezium/CDC feeding Kafka.

## Source

- Issue on the web: https://designgurus.substack.com/p/how-to-prevent-double-charges-3-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1cb98c472e6ac7)
