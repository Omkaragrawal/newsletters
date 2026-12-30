---
title: "Kafka Delivery Guarantees: At Most Once, At Least Once, and What \"Exactly Once\" Really Means"
source: "System Design Interview Roadmap"
date: 2026-12-24
topic: kafka-messaging
tags: [kafka, exactly-once, idempotency, delivery-semantics, interview-prep]
link: "https://systemdr.systemdrd.com/p/kafka-delivery-guarantees-at-most"
gmail_thread: "1a2a61ad25549945"
---

## Summary

Explains Kafka's three delivery guarantees through one order-processing crash: whether an order is skipped or charged twice depends on when the consumer commits its offset relative to doing the work. It covers producer-side duplicates and the idempotent producer, transactions for atomic multi-partition writes and read-process-write loops, and the key boundary: Kafka's exactly-once stops at Kafka, so external side effects need idempotent consumers. It ends with interview guidance and three practice scenarios.

## Key takeaways

- Kafka's exactly-once covers only Kafka: a card charge, email or Postgres write done by a consumer is not rolled back when the transaction aborts, so for external effects the real design is "at-least-once delivery, exactly-once effect" via an idempotency key (order or event ID) or by storing the result and the offset in one local DB transaction.
- The guarantee is set by commit order: commit then process gives at-most-once (crash skips the message); process then commit gives at-least-once (crash reprocesses it), the normal default, so every consumer must tolerate duplicates.
- Producer retries after a lost ack create duplicates; the idempotent producer (KIP-98) dedupes with a producer ID plus per-partition sequence numbers, and since Kafka 3.0 (KIP-679) `enable.idempotence=true` and `acks=all` are defaults. It holds only within one producer session and one partition.
- Transactions let a producer write to several partitions atomically and include consumer offsets in the same transaction; downstream readers need `isolation.level=read_committed`. Kafka Streams enables this with one setting.
- Interview levels: "Kafka gives exactly once" is L4; explaining commit order, idempotent producer and transactions is L5; drawing where exactly-once stops and how to make external effects idempotent is L6.
- Watch consumer lag, redelivery counts and aborted transactions in production.

## Links

- KIP-98: Exactly Once Delivery and Transactional Messaging — The Kafka proposal that introduced the idempotent producer and transactions. (not read: from issue text; redirect-only link)
- KIP-679: Producer will enable the strongest delivery guarantee by default — The proposal that made idempotence and acks=all the producer defaults from Kafka 3.0. (not read: from issue text; redirect-only link)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed log; idempotent producer, transactions and read_committed isolation provide exactly-once inside Kafka. · area: messaging-queues
- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Kafka's stream processing library; exactly-once processing is a single config setting. · area: messaging-queues

## Worth learning next

- Implementing an idempotent consumer in Node.js with KafkaJS: a processed-events table keyed on event ID, written in the same Postgres transaction as the business change.
- Transactional outbox vs Kafka transactions for webhook and payment pipelines.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/kafka-delivery-guarantees-at-most
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a61ad25549945)
