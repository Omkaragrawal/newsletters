---
title: "Week 13: API and Service Layer"
source: "System Design Course (systemdr)"
date: 2026-11-28
topic: backend-apis
tags: [api-gateway, rate-limiting, webhooks, multi-tenancy, idempotency]
link: "https://sdcourse.substack.com/p/week-13-api-and-service-layer"
---

## Summary

A course lesson that builds the public API layer for a log platform: a Spring Boot gateway with REST ingest and search, GraphQL queries, usage reporting and webhook management, plus SDKs and a CLI. The free portion explains the four design patterns behind it: the gateway owns the contract, capacity is priced rather than counted, batch modes encode consistency choices, and webhooks are delivered from a queue rather than inline.

## Key takeaways

- Clients never talk to Kafka or Postgres directly; a stable gateway contract keeps storage and messaging swappable.
- Cost-weighted token bucket: charge more for larger bodies (1 + ceil(bytes/16 KiB) tokens), implemented with a Redis Lua script in distributed mode.
- Monthly byte quotas are reserved on accept and refunded on publish failure, so a downstream outage doesn't burn customer budget.
- Batch ingest supports PARTIAL (per-item statuses, often HTTP 207) and ATOMIC (all-or-nothing) semantics, with idempotency replay.
- Webhooks are rows in a deliveries table processed by a worker (PENDING to IN_FLIGHT to DELIVERED or DEAD) with signed payloads, so customer endpoint latency never blocks ingest.

## Worth learning next

- Implementing a cost-weighted token bucket in Node.js with Redis Lua scripts.
- An outbox-style webhook delivery worker with HMAC signatures, retries and dead-lettering.
- HTTP 207 Multi-Status responses for partial batch APIs.
