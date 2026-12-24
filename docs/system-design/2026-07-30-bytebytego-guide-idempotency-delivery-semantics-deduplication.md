---
title: "A Detailed Guide to Idempotency, Delivery Semantics, and Deduplication"
source: "ByteByteGo"
date: 2026-07-30
topic: system-design
tags: [idempotency, delivery-semantics, deduplication, exactly-once, retries]
link: "https://blog.bytebytego.com/p/a-detailed-guide-to-idempotency-delivery"
gmail_thread: "19fb3ac266a28fa8"
---

## Summary

Starts from a payment request that times out: the charge may have succeeded with the reply lost, or the request may never have arrived, and the caller can't tell which. Retrying risks a double charge and not retrying risks no charge, so idempotency is what makes the retry safe. The full article covers the three delivery semantics, where duplicates enter a producer-broker-consumer path, naturally idempotent operations versus endpoints engineered to be idempotent, idempotency keys and how they fail, time-limited deduplication windows and what "exactly-once" really means. Partial note: the email carries only the introduction and outline; the body is for paid subscribers.

## Key takeaways

- A timeout gives the same signal whether the operation succeeded or never ran, so any retried side effect (charges, emails, stock moves) must be made idempotent on the server side.
- "Set balance to 500" is idempotent by nature; "add 500 to balance" is not. Most business operations are the second kind, so idempotency has to be engineered, usually with a client-supplied idempotency key stored alongside the result.
- Duplicates can enter at three points (producer retries, broker redelivery, consumer reprocessing), and a fix at one point does nothing for the other two.
- Every deduplication scheme keeps keys for a limited window; a retry that arrives after the window is treated as new, so know and document that limit.
- "Exactly-once" in practice means at-least-once delivery plus idempotent or deduplicated processing within a defined boundary.

## Links

- [Full article](https://blog.bytebytego.com/p/a-detailed-guide-to-idempotency-delivery) — Covers delivery semantics, duplicate entry points, idempotency keys, deduplication windows and the limits of exactly-once. (not read: paywall)

## Worth learning next

- Idempotency keys for webhook and payment APIs in Node.js: storing key plus response in Postgres or Redis with a unique constraint and TTL.
- Kafka idempotent producers and transactions, and why consumers still need idempotent handlers.

## Source

- Issue on the web: https://blog.bytebytego.com/p/a-detailed-guide-to-idempotency-delivery
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fb3ac266a28fa8)
