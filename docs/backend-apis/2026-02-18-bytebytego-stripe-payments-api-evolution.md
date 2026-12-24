---
title: "The First 10-Year Evolution of Stripe's Payments API"
source: "ByteByteGo"
date: 2026-02-18
topic: backend-apis
tags: [api-design, payments, state-machines, webhooks, case-study]
link: "https://blog.bytebytego.com/p/the-first-10-year-evolution-of-stripes"
gmail_thread: "19c719b09e795c6b"
---

## Summary

A walk through how Stripe's payment API moved from Tokens and Charges (2011) through ACH, Bitcoin receivers and the Sources API, to PaymentIntents and PaymentMethods (2018). Each step was forced by payment methods that finalise later or need the customer to act first, which broke an API designed around the card as the default. The redesign came from a four-engineer, one-PM team that spent three months on first-principles design, and launching it took almost two more years because it made the simple card case harder.

## Key takeaways

- Design for the general case, not the first one: cards were the outlier (instant finality, merchant-initiated); most methods are asynchronous or customer-initiated, so a synchronous Charge became the wrong foundation.
- Classify payment methods on two axes: when the payment is finalised (instantly, an hour for Bitcoin, days for ACH) and who initiates it (merchant or customer).
- Split "how" from "what": PaymentMethod is stateless instrument data; PaymentIntent is the one stateful object for an attempt to pay (amount, currency) and can be retried with different methods.
- One state machine for every method: requires_payment_method → requires_confirmation → requires_action → processing → succeeded. There is no failed state; a failed attempt goes back to requires_payment_method.
- Sources failed in practice: if the browser dropped after a bank redirect (iDEAL), the server never created the Charge and the money was auto-refunded; merchants also juggled two state machines, parallel sync and webhook paths, and double-charge guards.
- With PaymentIntents the server-side intent survives client disconnects and one `payment_intent.succeeded` webhook drives fulfilment off the money-collection path.
- Package complexity rather than hide it: `error_on_requires_action` gives a Charges-like card-only flow whose name tells you exactly what to remove when you go global.
- Migrate with compromise (Charges created behind each PaymentIntent kept reporting working) and invest in tooling: Stripe CLI for local webhooks, Stripe Samples, a dashboard that shows the state machine, and rewritten docs.
- Four clearly defined abstractions are simpler than two overloaded ones; product debt in public APIs is hard to pay down because adding parameters is easier than adding abstractions.

## Links

- [Stripe's payments APIs: The first 10 years](https://stripe.dev/blog/payment-api-design) — Stripe's own engineering post the article is based on, covering the move from Charges and Sources to PaymentIntents and the design process behind it. (not read: fetch limit)

## Packages and tools

- [Stripe.js](https://docs.stripe.com/js) — Browser library that sends card details straight to Stripe so they never touch the merchant's server (eases PCI scope). · area: security
- [Stripe CLI](https://github.com/stripe/stripe-cli) — Command-line tool for testing and forwarding Stripe webhooks locally. · area: cli-terminal
- [Stripe Samples](https://github.com/stripe-samples) — Working example integrations for learning the APIs by example. · area: utilities

## Worth learning next

- Model your own payment flows as one explicit state machine with idempotent webhook handlers in Node.js, the way PaymentIntents does.
- Webhook reliability: retries, signature checks, deduplication and reconciliation when your endpoint is down.
- API versioning and migration strategy for breaking abstraction changes in a public API.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-first-10-year-evolution-of-stripes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c719b09e795c6b)
