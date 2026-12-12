---
title: "Day 87: Rate Limiting and Quota Management"
source: "sdcourse"
date: 2026-12-01
topic: system-design
tags: [rate-limiting, redis, token-bucket, quotas, multi-tenancy]
link: "https://sdcourse.substack.com/p/day-87-rate-limiting-and-quota-management"
gmail_thread: "1a230ca7efb4e3a1"
---

## Summary

A course lesson for a multi-tenant log ingestion platform that builds a cost-weighted token bucket in a Redis Lua script shared by several gateway replicas, plus monthly ingest quotas backed by a Kafka-to-PostgreSQL usage ledger. The core argument is that rate limits and quotas are different problems: one protects capacity over seconds and can be approximate, the other enforces a billing contract over a month and must be reconstructable.

## Key takeaways

- Rate limits protect capacity, tolerate small errors and should fail open; quotas must match the invoice, so keep them out of a single async-replicated Redis key and back them with a durable, deduplicated ledger (here Kafka to PostgreSQL keyed by request ID).
- Different semantics in code: rate-limit tokens are never refunded, quota bytes are refunded on failed delivery; respond 429 with Retry-After for rate limits but 403 for exhausted quotas, since clients auto-retry 429.
- Fixed windows allow double bursts at boundaries, sliding logs are memory heavy, sliding-window counters are a cheap approximation; a token bucket gives separate knobs for burst (capacity) and sustained rate (refill).
- Make the read-compute-write atomic with a Lua script, and use Redis's own `TIME` inside the script so skewed pod clocks cannot mint free tokens (older Redis versions reject writes after non-deterministic commands).
- Atomic scripts cost throughput (roughly half a bare INCR in their benchmark), so plan capacity on the scripted number; use `{tenant}` hash tags to keep a tenant's keys in one Cluster slot.
- Keep a degraded mode that enforces approximate local limits when Redis is unreachable, and remember that ingest spikes exactly when customers have incidents.

## Links

- [Day 87: Rate Limiting and Quota Management](https://sdcourse.substack.com/p/day-87-rate-limiting-and-quota-management) — The lesson itself, which has no outbound links; the free preview compares rate-limit algorithms and explains the atomic Lua token bucket on Redis's clock, and the rest is for paid subscribers.

## Packages and tools

- [Redis](https://redis.io) — Shared token-bucket state for all gateway replicas, with TIME inside the script, redis-benchmark for capacity and Redis Cluster hash tags per tenant · area: databases-orms
- [Lua](https://www.lua.org) — Makes the read-compute-write of the bucket atomic inside Redis · area: utilities
- [Apache Kafka](https://kafka.apache.org) — Carries usage events to the quota ledger · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org) — Durable, deduplicated usage ledger that backs monthly quotas · area: databases-orms
- [Amazon API Gateway](https://aws.amazon.com/api-gateway/) — Cited as a managed gateway with token-bucket throttling · area: devops-infra
- [Cloudflare Rate Limiting](https://www.cloudflare.com/application-services/products/rate-limiting/) — Cited as an edge rate-limiting service · area: security

## Worth learning next

- Implementing a Redis Lua token bucket in a Node.js gateway (ioredis `defineCommand`) with per-tenant overrides.
- Load shedding and retry-with-jitter policies on the client side to complement server-side limits.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-87-rate-limiting-and-quota-management
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a230ca7efb4e3a1)
