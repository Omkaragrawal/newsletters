---
title: "Retry vs. Circuit Breaker vs. Bulkhead"
source: "The Coding Gopher"
date: 2026-12-05
topic: backend-apis
tags: [resilience, retries, circuit-breaker, bulkhead, timeouts]
link: "https://thecodinggopher.substack.com/p/retry-vs-circuit-breaker-vs-bulkhead"
---

## Summary

Contrasts three resilience patterns by the question each answers: retry (was that a blip?), circuit breaker (is the dependency dead?) and bulkhead (will it take everything else down?). It covers how to make retries safe, how a breaker's states work and how to tune it, and common misconfigurations. The email truncates at the bulkhead section.

## Key takeaways

- Prerequisite for all three: an explicit timeout on every network call; many clients default to none, leaving threads parked forever.
- Retries need exponential backoff with jitter and idempotency (idempotency keys for POSTs such as payments). Retry 503, 429 and connection timeouts; never 400/401.
- Cap attempts (~3) and cap the share of outbound traffic that can be retries; if 40% of calls are retries the system is eating itself.
- Retries multiply across layers (3 x 3 x 3 = 27 calls); exactly one layer should own retries.
- Circuit breaker states: CLOSED (count failures) to OPEN (fail instantly) after a threshold, then HALF-OPEN trial calls to close or reopen. It protects caller threads and gives the callee room to recover.
- Breaker pitfalls: no fallback (fail fast is useless without cached/default/degraded responses), count-based thresholds on high-traffic endpoints (use failure rate over a rolling window, e.g. 50% of last 100), and breakers scoped too broadly (scope per dependency or endpoint).

## Worth learning next

- Wiring timeouts, retries with jitter and a circuit breaker around outbound calls in Node.js (AbortSignal.timeout, opossum).
- Bulkheads in Node.js: separate connection pools and concurrency limits per dependency.
