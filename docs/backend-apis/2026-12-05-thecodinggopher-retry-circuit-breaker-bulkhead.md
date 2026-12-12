---
title: "Retry vs. Circuit Breaker vs. Bulkhead"
source: "The Coding Gopher"
date: 2026-12-05
topic: backend-apis
tags: [resilience, retries, circuit-breaker, bulkhead, timeouts]
link: "https://thecodinggopher.substack.com/p/retry-vs-circuit-breaker-vs-bulkhead"
gmail_thread: "1a242dbe72652104"
---

## Summary

Contrasts three resilience patterns by the question each answers: retry (was that a blip?), circuit breaker (is the dependency dead?) and bulkhead (will it take everything else down?). It covers how to make retries safe, how a breaker's states work and how to tune it, and common misconfigurations. It closes with bulkheads and the order to nest all three.

## Key takeaways

- Prerequisite for all three: an explicit timeout on every network call; many clients default to none, leaving threads parked forever.
- Retries need exponential backoff with jitter and idempotency (idempotency keys for POSTs such as payments). Retry 503, 429 and connection timeouts; never 400/401.
- Cap attempts (~3) and cap the share of outbound traffic that can be retries; if 40% of calls are retries the system is eating itself.
- Retries multiply across layers (3 x 3 x 3 = 27 calls); exactly one layer should own retries.
- Circuit breaker states: CLOSED (count failures) to OPEN (fail instantly) after a threshold, then HALF-OPEN trial calls to close or reopen. It protects caller threads and gives the callee room to recover.
- Breaker pitfalls: no fallback (fail fast is useless without cached/default/degraded responses), count-based thresholds on high-traffic endpoints (use failure rate over a rolling window, e.g. 50% of last 100), and breakers scoped too broadly (scope per dependency or endpoint).
- Bulkhead: give each dependency its own capped share of resources (for example a 100-thread pool split 20 recommendations / 40 checkout / 40 search) so a slow dependency only exhausts its own slice. A semaphore is the cheap default; a per-dependency thread pool isolates better at more memory cost. Size from measured concurrency plus headroom.
- Nesting order, outermost first: Retry, CircuitBreaker, Timeout, Bulkhead, then the call. Retry outside the breaker means retries stop once the circuit opens.

## Links

- [Retry vs. Circuit Breaker vs. Bulkhead](https://thecodinggopher.substack.com/p/retry-vs-circuit-breaker-vs-bulkhead) — The post itself; it has no outbound content links. It frames retry, circuit breaker and bulkhead by the question each answers, explains safe retries with backoff, jitter and idempotency, the breaker's three states and tuning, bulkheads as per-dependency resource caps, and the order to nest the three around a call.

## Worth learning next

- Wiring timeouts, retries with jitter and a circuit breaker around outbound calls in Node.js (AbortSignal.timeout, opossum).
- Bulkheads in Node.js: separate connection pools and concurrency limits per dependency.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/retry-vs-circuit-breaker-vs-bulkhead
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a242dbe72652104)
