---
title: "The Inbox Pattern: Guaranteed Idempotency in Distributed Systems"
source: "Pragmatic Engineers"
date: 2026-09-28
topic: kafka-messaging
tags: [idempotency, inbox-pattern, transactional-outbox, event-driven]
link: "https://pragmaticengineers.substack.com/p/the-inbox-pattern-guaranteed-idempotency"
gmail_thread: "1a0e5ff9d303ee95"
---

## Summary

A short explainer of the inbox pattern, the consumer-side partner of the transactional outbox. A consumer records each processed message ID in an inbox table in the same local transaction as its business update, so redelivered messages (common under at-least-once brokers) are detected and skipped. It walks through the flow and lists use cases in e-commerce, payments, chat delivery and CDC consumers.

## Key takeaways

- Flow: on receipt, look up the message ID in the inbox table; if present, just ACK; if new, run business logic and insert the ID (with timestamp/status) in one transaction, commit, then ACK.
- It covers the crash-after-commit-before-ACK case: the broker redelivers, the next instance finds the ID and ACKs without re-running side effects.
- Use it wherever a duplicate costs money or stock: payment captures, ledger entries, wallet top-ups, inventory deductions.
- CDC consumers can record event IDs so search indexes and warehouses do not re-apply old events.
- Pair with the outbox on the producer side to get effectively-once processing end to end.

## Links

- [The Inbox Pattern: Guaranteed Idempotency in Distributed Systems](https://pragmaticengineers.substack.com/p/the-inbox-pattern-guaranteed-idempotency) — The post itself; no other links.

## Worth learning next

- Implementing an inbox table with a unique constraint on message ID in Postgres for a KafkaJS consumer, plus a retention/cleanup job.
- Choosing a stable message ID (producer-assigned event ID vs topic-partition-offset).

## Source

- Issue on the web: https://pragmaticengineers.substack.com/p/the-inbox-pattern-guaranteed-idempotency
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e5ff9d303ee95)
