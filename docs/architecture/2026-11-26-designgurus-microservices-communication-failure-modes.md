---
title: "The Hidden Cost of Microservices: 12 Failure Modes of Service-to-Service Communication"
source: "System Design Nuggets"
date: 2026-11-26
topic: architecture
tags: [microservices, resilience, retries, circuit-breaker, idempotency]
link: "https://designgurus.substack.com/p/the-hidden-cost-of-microservices"
gmail_thread: "1a21438e654d2b9a"
---

## Summary

Catalogues what breaks when in-process function calls become network calls between services, framing it as the itemised bill for microservices rather than an argument against them. The email version covers the arithmetic of availability, tail latency and amplification, then the first four of twelve failure modes with detection and defences; the rest is cut off for paid readers.

## Key takeaways

- Availability multiplies across serial dependencies: three services at 99.9% give about 99.7% (roughly 26 hours/year down); ten give about 99.0%.
- Tail latency compounds with fan-out: with 100 parallel calls each 1% likely to be slow, about 63% of requests hit a slow call; serial calls add up.
- Retries multiply: three tiers retrying three times each can turn one action into 27 calls at the bottom.
- Ambiguous timeouts (did it run?) cause double charges; defend with idempotency keys on every state-changing call, query-before-retry, outbox and sagas, and reconciliation jobs.
- Slow is worse than down: a slow dependency exhausts the caller's threads or connections and failure climbs the call graph. Use timeouts shorter than the caller's deadline with deadline propagation, circuit breakers, per-dependency bulkheads, graceful degradation and load shedding.
- Retry storms can leave a system in a metastable overloaded state: exponential backoff with full jitter, retry budgets (~10% of traffic), retry at one layer only, and only for idempotent operations. Gray failures (instances that pass shallow health checks but are slow) need per-instance percentiles, outlier ejection, deep health checks and least-outstanding-request balancing.

## Links

- [The Hidden Cost of Microservices: 12 Failure Modes of Service-to-Service Communication](https://designgurus.substack.com/p/the-hidden-cost-of-microservices) — The article itself, which has no outbound links. Its free part works through the availability, tail-latency and retry-amplification arithmetic and the first four failure modes (ambiguous timeouts, cascading resource exhaustion, retry storms, gray failure), each with a story, detection signals and defences; the other eight modes are for paid subscribers.

## Worth learning next

- Implementing timeouts, retries with jitter, circuit breakers and bulkheads in Node.js HTTP clients (undici, opossum).
- Idempotency keys and the transactional outbox for payment flows.

## Source

- Issue on the web: https://designgurus.substack.com/p/the-hidden-cost-of-microservices
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21438e654d2b9a)
