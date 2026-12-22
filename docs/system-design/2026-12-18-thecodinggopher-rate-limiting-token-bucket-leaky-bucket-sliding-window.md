---
title: "Rate Limiting: Token Bucket vs. Leaky Bucket vs. Sliding Window"
source: "The Coding Gopher"
date: 2026-12-18
topic: system-design
tags: [rate-limiting, token-bucket, redis, api-gateway]
link: "https://thecodinggopher.substack.com/p/rate-limiting-token-bucket-vs-leaky"
gmail_thread: "1a285cf239f4355d"
---

## Summary

A comparison of rate-limiting algorithms framed around one question: should a client allowed 100 requests a minute be able to send all 100 in the first second? The free part walks through fixed window, sliding window log, sliding window counter and token bucket, with Redis-style pseudocode and the failure mode of each; the leaky bucket section and the cheat sheet are behind the paywall. Paid post: only the free preview is covered.

## Key takeaways

- Choosing the algorithm silently chooses your burst policy: token bucket separates burst size (capacity) from sustained rate (refill), which is why it is the most widely used; set capacity below your per-minute rate if the downstream can't take a full minute's traffic at once.
- Fixed window (`INCR` plus `EXPIRE` on a per-minute key) is cheap but lets a client send double the limit across a window boundary (100 at 11:59:30 and 100 at 12:00:01), and cron-scheduled clients hit this by accident.
- Sliding window log is exact but stores one timestamp per request per client, so it doesn't scale to high-volume clients.
- Sliding window counter estimates with `current + previous × (1 − progress into window)`: two integers per client, no boundary burst, small error from assuming even traffic; it is the pragmatic default many gateways ship.
- Token bucket needs no background refill job: store tokens and a last-refill timestamp and compute `min(capacity, tokens + elapsed × rate)` lazily on each request.

## Links

- [Rate Limiting: Token Bucket vs. Leaky Bucket vs. Sliding Window](https://thecodinggopher.substack.com/p/rate-limiting-token-bucket-vs-leaky) — The post itself; the email's other links are course promotions.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store used for the counters, sorted sets and token state in every example. · area: databases-orms

## Worth learning next

- Implement a token bucket and a sliding window counter for an Express or Fastify API using Redis with a Lua script for atomicity, and return 429 with `Retry-After`.
- Leaky bucket as a queue-based smoother for protecting a fragile downstream, and how gateways (Envoy, NGINX, AWS API Gateway) implement limits.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/rate-limiting-token-bucket-vs-leaky
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a285cf239f4355d)
