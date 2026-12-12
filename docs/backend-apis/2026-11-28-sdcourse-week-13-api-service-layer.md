---
title: "Week 13: API and Service Layer"
source: "System Design Course (systemdr)"
date: 2026-11-28
topic: backend-apis
tags: [api-gateway, rate-limiting, webhooks, multi-tenancy, idempotency]
link: "https://sdcourse.substack.com/p/week-13-api-and-service-layer"
gmail_thread: "1a220dc579a22cdc"
---

## Summary

A course lesson that builds the public API layer for a log platform: a Spring Boot gateway with REST ingest and search, GraphQL queries, usage reporting and webhook management, plus SDKs and a CLI. The free portion explains the four design patterns behind it: the gateway owns the contract, capacity is priced rather than counted, batch modes encode consistency choices, and webhooks are delivered from a queue rather than inline.

## Key takeaways

- Clients never talk to Kafka or Postgres directly; a stable gateway contract keeps storage and messaging swappable.
- Cost-weighted token bucket: charge more for larger bodies (1 + ceil(bytes/16 KiB) tokens), implemented with a Redis Lua script in distributed mode.
- Monthly byte quotas are reserved on accept and refunded on publish failure, so a downstream outage doesn't burn customer budget.
- Batch ingest supports PARTIAL (per-item statuses, often HTTP 207) and ATOMIC (all-or-nothing) semantics, with idempotency replay.
- Webhooks are rows in a deliveries table processed by a worker (PENDING to IN_FLIGHT to DELIVERED or DEAD) with signed payloads, so customer endpoint latency never blocks ingest.

## Links

- [Week 13: API and Service Layer](https://sdcourse.substack.com/p/week-13-api-and-service-layer) — The lesson itself, which has no outbound links; the free preview explains the gateway contract, cost-weighted rate limits, batch consistency modes and queued webhooks, and the rest is for paid subscribers.

## Packages and tools

- [Spring Boot](https://spring.io/projects/spring-boot) — Java framework for the public API gateway · area: web-frameworks
- [GraphQL](https://graphql.org) — Query API offered beside REST · area: web-frameworks
- [Apache Kafka](https://kafka.apache.org) — Internal transport clients never touch directly · area: messaging-queues
- [Redis](https://redis.io) — Holds the distributed token buckets · area: databases-orms
- [Lua](https://www.lua.org) — Scripting language for the atomic Redis rate-limit script · area: utilities
- [PostgreSQL](https://www.postgresql.org) — Stores quotas, usage and the webhook deliveries table · area: databases-orms
- [Amazon CloudWatch Logs](https://aws.amazon.com/cloudwatch/) — Cited as a comparable hosted log API · area: observability
- [Datadog](https://www.datadoghq.com) — Cited as a comparable hosted log platform · area: observability

## Worth learning next

- Implementing a cost-weighted token bucket in Node.js with Redis Lua scripts.
- An outbox-style webhook delivery worker with HMAC signatures, retries and dead-lettering.
- HTTP 207 Multi-Status responses for partial batch APIs.

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-13-api-and-service-layer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a220dc579a22cdc)
