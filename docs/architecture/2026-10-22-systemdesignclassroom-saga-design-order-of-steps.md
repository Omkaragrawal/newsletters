---
title: "Good Saga Design Starts with the Order of the Steps"
source: "System Design Classroom"
date: 2026-10-22
topic: architecture
tags: [saga, distributed-transactions, idempotency, payments, durable-execution, microservices]
link: "https://newsletter.systemdesignclassroom.com/p/good-saga-design-starts-with-the-order-of-the-steps"
gmail_thread: "1a1636fb51541658"
---

## Summary

A detailed guide to ordering saga steps, built around a checkout that sent confirmation emails, charged cards and then refunded and apologised when stock ran out. Every compensation worked; the bug was the order. The article classifies steps as compensatable, pivot (point of no return) or retriable, gives three questions to place each step, and shows a reordered checkout (reserve, authorize, allocate, capture, then email and warehouse notification) with orchestrator pseudocode and Stripe's authorize/capture split. It closes with production edge cases and a review checklist.

## Key takeaways

- Order zones: cheap-to-undo compensatable steps first (most-likely-to-fail first), then one pivot that commits, then retriable steps that can never reject the committed outcome.
- Placement questions: can the step reject the business outcome (no means post-pivot)? Is undo cheap with little customer impact (yes means pre-pivot)? Is there already a pivot (if so, split one step into a cheap hold plus a final commit)?
- Hold-then-commit is the general fix: card authorization then capture (`capture_method: manual` in Stripe), reservation then allocation, draft then publish, seat hold then ticket.
- A reservation with a TTL must be atomically converted into a non-expiring allocation before the pivot, or it can expire while capture is in flight and the stock gets sold twice.
- The orchestrator records intent before calling a step, so rollback can undo a step that committed but never replied; every undo must be safe if the step never ran, and the service must remember cancellations so a late request cannot resurrect them.
- A pivot timeout is "unknown", not failure: the pivot must be idempotent and queryable. Use one idempotency key per attempt (`{sagaExecutionId}:{stepName}`), never a new key per retry; Stripe may prune keys after 24 hours, so persist and reconcile.
- Post-pivot failures retry with backoff and end in a dead-letter queue and a human, never in compensating a paid order; use semantic locks (PENDING) since sagas give up isolation.

## Links

- [Good Saga Design Starts with the Order of the Steps](https://newsletter.systemdesignclassroom.com/p/good-saga-design-starts-with-the-order-of-the-steps) — The article itself, which cites no outside sources. It shows how a checkout that charged before checking stock had working compensations but the wrong order, and explains how to sort steps into compensatable, pivot and retriable zones, with orchestrator pseudocode and a review checklist.

## Packages and tools

- [Stripe](https://stripe.com/) — Payments API used as the example of splitting a charge into authorize and later capture (manual capture) so the payment becomes a hold before the pivot. · area: utilities

## Worth learning next

- Implementing an orchestrated saga in Node.js with a durable execution engine (Temporal, Inngest) plus the transactional outbox.
- Payment gateway auth/capture flows and authorization expiry handling.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/good-saga-design-starts-with-the-order-of-the-steps
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1636fb51541658)
