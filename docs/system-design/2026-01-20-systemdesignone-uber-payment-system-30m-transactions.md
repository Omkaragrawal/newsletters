---
title: "How Uber Payment System Handles 30 Million Transactions Per Day"
source: "System Design One"
date: 2026-01-20
topic: system-design
tags: [payments, tokenization, security, reliability, case-study]
link: "https://newsletter.systemdesign.one/p/payment-system-design"
gmail_thread: "19bdb17ac03a0c7b"
---

## Summary

Issue #114, part 1 of a payment system design series using Uber as the case study. It frames the three hard problems of payments at scale: keeping card data off phones and servers, splitting one charge between driver, platform, taxes and fees, and staying reliable when banks, card networks and payment providers time out or fail. The free part covers only the first step, adding a payment method through the provider's SDK and storing a scoped token; the rest of the design is in the paid tier.

## Key takeaways

- Never let card numbers touch your app servers: the payment provider's mobile SDK sends card details straight to the provider, which returns a reusable token that stands in for the card. This keeps you out of most PCI compliance scope.
- Bind metadata (merchant account, app, payment method type) to the token so it is scoped: a stolen token can only be used by that merchant for allowed charges, so it is worthless elsewhere.
- Money does not move directly rider to driver; a payment system must model disbursement (splits to driver, platform, tax and fees) as its own concern.
- External payment rails fail with timeouts and partial outages, so the design must assume unknown outcomes and retries (the series' later parts cover this, behind the paywall).

## Links

- [Eraser](https://www.eraser.io/) — Diagramming tool the author uses for the block diagrams. (not read: fetch limit)

## Packages and tools

- [Eraser](https://www.eraser.io/) — Diagram-as-code and whiteboard tool for architecture diagrams. · area: utilities

## Worth learning next

- Idempotency keys and retry handling for payment provider calls (unknown outcomes after timeouts).
- Double-entry ledgers for modelling splits and payouts.
- Webhook-driven reconciliation between your ledger and the provider's records.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/payment-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdb17ac03a0c7b)
