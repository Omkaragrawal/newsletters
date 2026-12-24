---
title: "Bad Retries Can Break Good Systems"
source: "System Design Classroom"
date: 2026-05-09
topic: system-design
tags: [retries, backoff, jitter, idempotency, circuit-breaker, resilience]
link: "https://newsletter.systemdesignclassroom.com/p/bad-retries-can-break-good-systems"
gmail_thread: "19e0c8f39a398c79"
---

## Summary

Raul Junco walks through transient-fault handling using an order service that calls an inventory service and times out on a reservation that may or may not have happened. He shows how naive retries turn a short dependency slowdown into a retry storm, then builds up the controls in order: exponential backoff, jitter, retry budgets with clear ownership, idempotency keys for writes, circuit breakers, and fallbacks chosen per operation. It ends with a six-question checklist and the metrics that show whether retries are quietly becoming the normal path.

## Key takeaways

- A timeout doesn't tell you the write failed: the downstream may have reserved stock after the caller gave up, so retrying a write without an idempotency key can double-reserve.
- Retries don't remove failure, they add load; uncontrolled retries from many clients create a feedback loop (retry storm) that can be worse than not retrying at all.
- Backoff lowers pressure but synchronises clients into waves; add jitter so retries spread out.
- Every retry policy needs three limits: max attempts, per-attempt timeout and a total time budget. User-facing calls get seconds; background jobs can retry for minutes or hours and then go to a dead-letter queue.
- Retries hide across layers (frontend, API, SDK, HTTP client, DB driver, worker); "we retry 3 times" can really mean dozens of attempts. Decide one owning layer per dependency.
- Idempotency done right stores the outcome, not just the key: decide key lifetime, which fields belong in the record, concurrent same-key handling and what to do when a key arrives with a different payload (for example `Idempotency-Key: order_123_line_1_reservation`).
- Circuit breaker states: closed, open (fail fast or fall back), half-open (a few probe requests). Fallbacks must be judged on what stale or partial data does to the user, such as "pending inventory confirmation" instead of a false "in stock".
- Pick behaviour per operation by correctness risk and user urgency: availability reads may serve cached data, reservations need idempotency and audit, fulfilment tasks retry long with a DLQ, confirmations fail clearly or stay pending.
- Metrics to watch: `retry_attempts_total`, `retry_exhausted_total`, `dependency_timeout_total`, `circuit_breaker_open_total`, `fallback_used_total`, `idempotency_key_reused_total`, `dead_letter_messages_total`. A high success rate can hide rising retry pressure.

## Worth learning next

- Implement a shared retry wrapper in Node.js (backoff, full jitter, total deadline via `AbortSignal.timeout`) and make sure only one layer uses it per dependency.
- Idempotency-key storage design in Postgres or Redis, including concurrent requests with the same key.
- Kafka consumer retry topics and dead-letter queues as the background-job version of a retry budget.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/bad-retries-can-break-good-systems
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e0c8f39a398c79)
