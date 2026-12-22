---
title: "Built for Reliability: How American Express Processes Payments at Scale"
source: "ByteByteGo"
date: 2026-09-09
topic: system-design
tags: [cell-based-architecture, payments, resilience, idempotency, routing, case-study]
link: "https://blog.bytebytego.com/p/built-for-reliability-how-american"
gmail_thread: "1a0825002964b3c3"
---

## Summary

A case study, based on a conversation with Amex Distinguished Engineer Ben Cane, of how American Express processes card authorizations on a cell-based architecture. Each cell is a self-sufficient copy of the payment stack and a single failure domain; a deliberately thin Global Transaction Router is the only path between cells and to card issuers. The article covers cell sizing, data locality, deterministic routing, what happens when a service fails mid-transaction, recovery semantics and the trade-offs accepted.

## Key takeaways

- A cell is defined by its failure boundary, not by infrastructure: it owns its microservices, databases and DNS, deploys alone, can be pulled from rotation, and has no synchronous cross-cell calls on the critical path. Cells divide by failure; microservices divide by function.
- Size a cell around the real-time journey (the minimum needed to produce an immediate approve/decline); after-the-fact processing can live elsewhere.
- Match data strategy to change rate: push immutable and semi-static reference data (exchange rates, merchant category codes) to every cell ahead of time instead of pull-then-cache, so no transaction pays for a cold cache; for dynamic data, route the transaction to the cell that holds the data (deterministic routing on partner, market, payment type).
- Keep the chokepoint dumb: the router has no business logic, minimal dependencies, non-persistent state, an async logger that drops records when its buffer fills, in-memory config that keeps last-known-good values, and runs active-active across regions.
- On a mid-transaction service failure, the orchestrator halts, returns the transaction to the router and a healthy cell restarts it from the original input; partial work is discarded rather than resumed, because resuming would create shared state between cells. Redoing a few hundred milliseconds is cheap for short payments; long jobs might favour checkpointing.
- Put the point of no return (the call to an external issuer) as late as possible to widen the window where rerouting is safe; beyond it, rely on a unique transaction ID carried across retries so downstream systems suppress duplicates.
- Fail back gradually with percentage-based traffic shifting so a recovered cell is validated under partial load.
- Accepted costs: duplicated services per cell, dropped application logs under pressure, lagging global dashboards, and rejecting a transaction when strongly consistent data can't be validated. Cells reduce blast radius, not failure frequency.

## Links

- [Built for Reliability: How American Express Processes Payments at Scale](https://blog.bytebytego.com/p/built-for-reliability-how-american) — The article itself; its reference, "Cell-based Architecture for Resilient Payment Systems", is only linked through a tracking redirect (not read: from issue text).

## Packages and tools

- [@workos/emulate](https://www.npmjs.com/package/@workos/emulate) — Runs the WorkOS auth API locally for testing login flows, webhooks and token refresh without production (sponsor) · area: testing

## Worth learning next

- Cell-based architecture on AWS (cell routers, shuffle sharding) and how it differs from multi-region active-active.
- Idempotency keys and duplicate suppression for payment and webhook pipelines.

## Source

- Issue on the web: https://blog.bytebytego.com/p/built-for-reliability-how-american
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0825002964b3c3)
