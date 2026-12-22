---
title: "Design an API Gateway — Walkthrough"
source: "System Design Interview Roadmap"
date: 2026-09-29
topic: system-design
tags: [api-gateway, rate-limiting, authentication, load-balancing, system-design-interview]
link: "https://systemdr.systemdrd.com/p/design-an-api-gateway-walkthrough"
gmail_thread: "1a0eb383844eb52b"
---

## Summary

An interview walkthrough for designing an API gateway at about 1M requests/second with under 5 ms p99 overhead. It frames the gateway as an ordered middleware chain: TLS termination, authentication (JWT or API key), rate limiting, routing, load balancing, forwarding with timeouts and retries, response transformation, and observability. A config plane stores routes and policies in etcd or Postgres and pushes them to gateways that cache them in memory. Health is tracked with active probes and passive circuit breakers. The email ends after the architecture step (free preview only).

## Key takeaways

- Clarify the latency budget first: if the gateway may add only ~5 ms p99, every middleware step must be in-memory or cached.
- Cache public keys for asymmetric JWT validation aggressively (the post suggests a 24 h TTL) rather than calling the auth service per request.
- Rate limit per API key and endpoint with a sliding-window counter in Redis.
- Push routing config to gateways via pub-sub and accept short staleness (around 30 s) instead of reading config per request.
- Combine active health checks with passive circuit breaking on error rates to drop bad upstreams.

## Links

- [Design an API Gateway — Walkthrough](https://systemdr.systemdrd.com/p/design-an-api-gateway-walkthrough) — the full walkthrough, including scaling and failure modes.

## Worth learning next

- Sliding-window vs token-bucket rate limiting in Redis.
- Building middleware chains in an Express/Fastify-style gateway.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-an-api-gateway-walkthrough
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0eb383844eb52b)
