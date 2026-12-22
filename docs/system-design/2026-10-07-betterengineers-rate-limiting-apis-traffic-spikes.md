---
title: "Rate Limiting: How APIs Stay Alive Under Traffic Spikes"
source: "Better Engineering from Better Engineers"
date: 2026-10-07
topic: system-design
tags: [rate-limiting, redis, system-design-interview, api-design]
link: "https://betterengineers.substack.com/p/rate-limiting-how-apis-stay-alive"
gmail_thread: "1a115ca1f6beac82"
---

## Summary

A full system design teardown of an API rate limiter: requirements, the five algorithms and when each breaks, the headers to return, a Redis key and config data model, three ways to make it work across many servers, and how real APIs (Stripe, GitHub, X, Cloudflare) do it. It ends with an interview cheat sheet.

## Key takeaways

- Fixed window counters let a client send 2x the limit across a window boundary; the sliding window log is exact but stores a timestamp per request.
- The sliding window counter (current + weighted previous window, O(1) per client) is what most large systems use; Cloudflare reported under 0.003% error.
- Token bucket allows bursts from saved tokens (good for user-facing APIs); leaky bucket smooths output to a fixed rate (good in front of a fragile DB or third-party API).
- Per-server counters let a client get N x the limit across N servers: use a central Redis with atomic `INCR` + `EXPIRE` in one round trip, or consistent-hash clients to one limiter node; periodic local-counter sync trades accuracy for edge latency.
- Targets: under 5 ms p99 per check, more available than the service it protects; most systems fail open with logging, with a circuit breaker if Redis latency passes ~10 ms.
- Include the endpoint in the key (`rate:{client}:{endpoint}:{window}`) because endpoints cost differently, layer limits (IP, user, user+endpoint, endpoint global) and short-circuit on the first hit.
- Always return `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` and `Retry-After` on 429.

## Links

- [Rate Limiting: How APIs Stay Alive Under Traffic Spikes](https://betterengineers.substack.com/p/rate-limiting-how-apis-stay-alive) — The post itself; its only other links are subscribe and archive links.

## Packages and tools

- [Redis](https://redis.io/) — Central counter store using `INCR`/`EXPIRE` and sorted sets (`ZADD`, `ZREMRANGEBYSCORE`, `ZCARD`) for the sliding log. · area: databases-orms

## Worth learning next

- Implementing a sliding window counter with a Redis Lua script in Node.js middleware.
- Rate limiting at the API gateway (AWS API Gateway usage plans, Envoy) vs in the service.

## Source

- Issue on the web: https://betterengineers.substack.com/p/rate-limiting-how-apis-stay-alive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a115ca1f6beac82)
