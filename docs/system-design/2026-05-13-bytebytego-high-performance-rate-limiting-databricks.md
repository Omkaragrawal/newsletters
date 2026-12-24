---
title: "High Performance Rate Limiting at Databricks"
source: "ByteByteGo"
date: 2026-05-13
topic: system-design
tags: [rate-limiting, token-bucket, sharding, tail-latency, case-study]
link: "https://blog.bytebytego.com/p/high-performance-rate-limiting-at"
gmail_thread: "19e21faf368a1575"
---

## Summary

A case study of how Databricks rebuilt its rate limiter after real-time model serving pushed traffic far past the original Envoy → Ratelimit Service → single Redis design. Two network hops with 10-20 ms P99 dominated every decision, consistent hashing for local counts suffered churn and hotspots, and Redis was a single point of failure. The team moved counters in memory on servers sharded by its Dicer routing layer, then removed the client round trip entirely with optimistic "batch-reporting", and finally switched every limit to token bucket. The price is accepting bounded overshoot (about 5%) instead of exact enforcement.

## Key takeaways

- Rate limiting is a counting problem with three coupled choices: the algorithm (fixed window, sliding window, token bucket), where state lives (shared Redis, in-memory, sharded in-memory) and the sync model (synchronous check per request vs local decisions with async reports).
- Per-second counts are transient, so they don't need durable storage: keep them in memory on the server that owns the key; losing a server on restart costs almost nothing.
- Optimistic batch-reporting: clients allow by default, count allowed/rejected per key, and every ~100 ms report to the server, which replies with which keys to reject, until when and at what rate. Rate-limit tail latency dropped about 10x and spiky inbound traffic became constant, predictable outbound reports.
- Bound the overshoot in layers: a server-computed rejection rate = (estimatedQps − limit) / estimatedQps, a client-side local limiter for obvious spikes, and token bucket, which can go negative and remembers excess instead of resetting at window boundaries.
- Fixed windows let a client send roughly double the limit across a window boundary; a token bucket without extra burst approximates a sliding window and closes that gap.
- Storage gates the algorithm: token bucket needs compare-and-set on every increment, slow in Redis at this QPS but nearly free in memory.
- Only pick this design if backends tolerate small overshoot; limits that cost real money or contracts per extra request need exact (synchronous) enforcement.
- Migration details: a localhost sidecar next to Envoy held the batch-reporting logic (Envoy is third-party code), and a Redis Lua script batched writes until in-memory counting was ready.

## Links

- [High performance ratelimiting at Databricks](https://www.databricks.com/blog/high-performance-ratelimiting-databricks) — Databricks' own post: the legacy Envoy plus single-Redis limiter replaced by in-memory counts sharded with Dicer, clients counting locally and reporting about every 100 ms so checks need no remote call, and token bucket replacing fixed windows; up to 10x better tail latency with server traffic growing sub-linearly.

## Packages and tools

- [Envoy](https://github.com/envoyproxy/envoy) — Ingress gateway that called the rate limit service; supports consistent-hash routing. · area: http-networking
- [envoyproxy/ratelimit](https://github.com/envoyproxy/ratelimit) — Envoy's reference rate limit service backed by Redis, the pattern Databricks started from. · area: http-networking
- [Redis](https://github.com/redis/redis) — Original shared counter store and single point of failure. · area: databases-orms
- [Dicer](https://www.databricks.com/blog) — Databricks' internal autosharding/routing layer that keeps state in memory while staying horizontally scalable. · area: devops-infra

## Worth learning next

- Implement a token bucket in Node.js with in-process state plus periodic async sync, and compare it with a Redis Lua sliding-window limiter under load.
- Consistent hashing hotspots and how authoritative key ownership (autosharding) differs from plain hash rings.
- Where exact enforcement is required (billing, quotas) versus where bounded overshoot is fine.

## Source

- Issue on the web: https://blog.bytebytego.com/p/high-performance-rate-limiting-at
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e21faf368a1575)
