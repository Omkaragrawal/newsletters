---
title: "Retries, Timeouts, and Idempotency"
source: "System Design A to Z"
date: 2026-12-03
topic: backend-apis
tags: [retries, idempotency, timeouts, resilience, payments]
link: "https://cracksystemdesign.substack.com/p/retries-timeouts-and-idempotency"
---

## Summary

Explains why naive retries cause duplicate side effects and retry storms, and how backoff, jitter, well-chosen timeouts and idempotency keys make retries safe. A checkout example shows a lost response followed by a retry that returns the stored result instead of charging twice.

## Key takeaways

- A client timeout is ambiguous: the request may never have arrived, may have succeeded with the response lost, or may have half-completed.
- Retry storms: retries add load to an already struggling service, making it slower and causing more retries. Exponential backoff gives breathing room; jitter (randomised waits) stops clients retrying in synchronised waves.
- Set timeouts from the dependency's real latency distribution (around p99), use shorter timeouts for retry attempts, and cap total time across all attempts.
- Idempotency keys: the client generates one key per logical operation and sends it on every attempt; the server stores processed keys with results and returns the stored result on repeats. The server is the authority on whether it already happened.
- Expire idempotency keys sensibly (too short reopens the double-charge window), retry only transient errors (not 400/403), and pair retries with circuit breakers.
- In interviews, state timeout, retry policy (bounded, backoff, jitter) and duplicate-prevention for every network call, especially payments and orders.

## Worth learning next

- Implementing idempotency-key middleware in Express/Fastify backed by Redis or Postgres unique constraints.
- Retry budgets and circuit breakers (e.g. opossum in Node.js) for outbound HTTP calls.
