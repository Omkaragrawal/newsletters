---
title: "System is unHealthy: Timeouts, Retries, Circuit Breaker, Backoff and Jitter"
source: "System Design From Scratch"
date: 2026-12-13
topic: system-design
tags: [retries, timeouts, circuit-breaker, backoff, jitter, resilience]
link: "https://systemdesignfromscratch.org/p/system-is-unhealthy-timeouts-retries"
gmail_thread: "1a26ef44b5405ddf"
---

## Summary

A walkthrough of the basic resilience toolkit for calls to other services: connection and request timeouts, when to retry, how retries at several layers multiply into retry storms, and how circuit breakers, retry token buckets, exponential backoff and jitter contain them.

## Key takeaways

- Retries multiply across layers: three services that each retry 3 times can send 3 x 3 x 3 = 27 attempts to the database for one user request. Retry at one layer, or cap retries with a budget.
- A retry token bucket caps retries by recent success: add a token for every N successful requests (say 10), spend one per retry, and cap the bucket (say 20), so retries can never exceed a fraction of healthy traffic.
- Set two timeouts: connection timeout (TCP handshake) and request timeout (waiting for the response). Start from the dependency's p99 latency including network, then tune with load tests; too small causes retry storms, too large holds resources.
- Retry only what can succeed: idempotent calls and server errors (5xx), not client errors (4xx) or malformed requests. Modelling errors as Retryable vs NonRetryable exceptions makes this explicit.
- Use exponential backoff (2, 4, 8, 16 s) plus jitter so 100 clients that failed together don't retry in lockstep; seeding the randomness per server (e.g. by IP) keeps it reproducible for debugging.
- Circuit breakers stop calls once failures pass a threshold, at the cost of slower recovery.

## Links

- [System is unHealthy: Timeouts, Retries, Circuit Breaker, Backoff and Jitter](https://systemdesignfromscratch.org/p/system-is-unhealthy-timeouts-retries) — The post itself, read from the email. Its other links are the author's books, socials, a course affiliate plug and a YouTube version, so none are listed.

## Worth learning next

- Retry budgets and circuit breakers in Node.js clients (for example opossum or undici's retry handling) and in a service mesh.
- AWS SDK retry modes (standard vs adaptive) and how they implement token-bucket retry quotas.

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/system-is-unhealthy-timeouts-retries
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26ef44b5405ddf)
