---
title: "Designing a Payment Backend with Stripe Integration"
source: "System Design One"
date: 2026-06-10
topic: system-design
tags: [payments, stripe, idempotency, webhooks, state-machines, system-design]
link: "https://newsletter.systemdesign.one/p/design-a-payment-system"
gmail_thread: "19eb11d0c136a273"
---

## Summary

Issue #152, a guest post by Hayk Simonyan, lays out a blueprint for a payment backend that uses Stripe as the payment service provider. Its framing: the hard problem is correctness when a component fails mid-transaction, not speed or features. The free part compares three ways to accept payments, walks a card payment through authorization, capture and settlement, sets out requirements and scale numbers, and describes a seven-part architecture. The database schema, idempotency and high-availability sections are for paid subscribers only.

## Key takeaways

- Exactly-once charging can't be guaranteed in a distributed system, so build it from at-least-once delivery, idempotent handlers at every hop (client to backend, backend to Stripe, webhook processing) and daily reconciliation against Stripe.
- Build vs buy: running your own processor needs licences (12-24 months, millions of dollars) and only pays off at billions in annual volume. A PSP at about 2.9% + $0.30 suits almost everyone (Shopify Payments runs on Stripe). Hosted Checkout is the fastest option but gives the least control.
- Money moves in three phases: authorization (1-3 s round trip; the issuer places a hold), capture (immediate for digital goods, delayed for physical goods; never more than the authorized amount), then clearing and settlement (T+1 to T+3; Stripe's US default is T+2).
- Holds can expire after about 7 days, so model AUTHORIZED and CAPTURED as separate states and run a job that finds stuck payments and expires them.
- On a $100 charge the fee splits into interchange (~$2.05, to the issuing bank), assessment (~$0.16, to the card network) and Stripe's markup (~$0.70).
- Choose consistency over availability: keep core payment data in an ACID SQL database. In the same transaction, update a mutable `payments` row and append to an immutable `payment_events` log.
- Webhook receiver: check the HMAC-SHA256 `Stripe-Signature` header, store the raw event, return 200 well inside Stripe's ~20 s timeout, and hand all processing to a queue (Kafka, SQS or RabbitMQ). Publish through a transactional outbox.
- Workers handle webhook processing, retries with exponential backoff, daily reconciliation and stuck-payment alerts. A double-entry, append-only ledger fixes mistakes with reversing entries, never with updates.
- Scale guide: 100k payments a day produce 500k-1M webhook events. Stripe's default rate limit is 100 req/s per account and 25 req/s per endpoint.

## Links

- [Hayk Simonyan on YouTube](https://youtube.com/@hayk.simonyan) — The guest author's channel on system design and preparing for senior engineering interviews. (not read: failed)

## Packages and tools

- [stripe](https://www.npmjs.com/package/stripe) — Stripe's server SDK. The post's design creates PaymentIntents through it and sends an idempotency key with every POST. · area: http-networking
- [Stripe.js / Stripe Elements](https://docs.stripe.com/js) — Card fields in Stripe-hosted iframes. They tokenize the card so the card number never reaches the merchant's server. · area: frontend-ui
- [Apache Kafka](https://kafka.apache.org/) — One of the queue options for decoupling webhook receipt from processing. Uber uses it as the backbone of its payment platform. · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed queue option for the webhook pipeline. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker option for the async webhook path. · area: messaging-queues

## Worth learning next

- Build a Node.js webhook receiver that checks the signature, stores the raw event and enqueues it, plus an idempotent worker with a state machine enforced in Postgres (for example a CHECK constraint or a transition table).
- The transactional outbox pattern, and how to relay outbox rows to Kafka or SQS.
- A double-entry ledger schema and a daily reconciliation job against the PSP's records.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/design-a-payment-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eb11d0c136a273)
