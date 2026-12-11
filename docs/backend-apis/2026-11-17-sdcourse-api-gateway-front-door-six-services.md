---
title: "Day 85: The API Gateway Problem — Putting a Front Door on Six Services"
source: "Hands On System Design (sdcourse)"
date: 2026-11-17
topic: backend-apis
tags: [api-gateway, idempotency, circuit-breaker, pagination, rfc-7807]
link: "https://sdcourse.substack.com/p/day-85-the-api-gateway-problem-putting"
---

## Summary

A course instalment that puts a Spring Boot API gateway in front of a Kafka-based log platform's internal services. It treats the gateway as a seam rather than a dumb proxy: protocol translation, one response/error envelope, auth, rate limits and circuit breakers live there, so internal services can change freely. The patterns are language-agnostic and map directly to Node.js gateways.

## Key takeaways

- Keep the gateway stateless and horizontally replicated; anything it needs lives in Redis or downstream.
- Use keyset cursors encoding `(created_at, id)` with `WHERE (created_at, id) > (?, ?) ORDER BY ... LIMIT n` instead of deep OFFSET pagination.
- Require an `Idempotency-Key` on ingest POSTs, store a hash of key + body in Redis with a 24 h TTL, and replay the cached response so retries don't double-publish to Kafka.
- Give each downstream its own circuit breaker and a real fallback (last cached result flagged `stale: true`) instead of retry storms.
- Normalise all errors to RFC 7807 `application/problem+json` with a trace ID extension.
- Rate limit by API key, not IP (NAT); use count-based breaker windows for low-traffic routes; monitor the gateway's own thread-pool saturation and log idempotency-key collisions at INFO.

## Worth learning next

- Implement idempotency keys with Redis in an Express/Fastify service.
- Circuit breakers in Node.js (e.g. opossum) with cached fallbacks.
