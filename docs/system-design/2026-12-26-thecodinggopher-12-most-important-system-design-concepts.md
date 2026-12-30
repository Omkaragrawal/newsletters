---
title: "The 12 Most Important System Design Concepts"
source: "The Coding Gopher"
date: 2026-12-26
topic: system-design
tags: [system-design, scalability, caching, rate-limiting, idempotency, interview-prep]
link: "https://thecodinggopher.substack.com/p/most-important-system-design-concepts"
gmail_thread: "1a2b383a103e1840"
---

## Summary

Twelve core system design ideas taught as one story: a small photo app grows, something breaks, one idea fixes it, and that fix brings the next problem. It covers stateless servers, load balancing, caching, CDNs, indexes, replication, sharding, queues, rate limits, idempotency, CAP and circuit breakers, each with a measured or worked number and its catch. It closes with interview advice: name the problem, then the idea, then the catch.

## Key takeaways

- For every concept, say the problem it fixes and the catch it brings; the catch is the part most interview answers leave out.
- Round-robin load balancing fails with unequal servers: in a simulation with one half-speed server, p99 was over 246 ms with turns and 84 ms with least-open-requests. Add health checks and a second balancer.
- Cache hit rate is non-linear in effect: 95% hits turns 1,000 reads into 50 queries, 80% into 200. Invalidate on write, add a TTL for what you forgot, and ask how stale each answer may be.
- An index on email in PostgreSQL 16 with 10M users cut a lookup from 112,704 pages and 505 ms to 5 pages and under 1 ms, but five indexes raised WAL for 200,000 inserts from 24 MB to 145 MB.
- Read-your-writes with replicas: replicas lag (usually under a second), so read from the leader for a few seconds after a user writes.
- Sharding: pick the key most queries already know; `hash % n` moved 80% of keys going from 4 to 5 shards, a consistent-hash ring moved 19%. Shard last.
- A queue cut a 2,140 ms upload response to 45 ms; at 120 jobs/s in and 100 out, 1,200 are waiting after a minute, so alert on the oldest message's age and expect duplicates.
- Rate limits must count in one shared place (four servers each counting a limit of 5 really allow 20) and return 429 with Retry-After.
- Idempotency keys plus a unique constraint stop a lost reply from charging twice; retry in one layer only, since three retries at each of three layers means 27 calls to a struggling service.

## Links

- The Twelve-Factor App: processes — The guide's rule that processes are stateless and session state lives in a backing store. (not read: from issue text; redirect-only link)
- nginx: load balancing methods — Docs showing round robin as nginx's default method, plus least connections. (not read: from issue text; redirect-only link)
- PostgreSQL: standby servers and replication — Docs behind the claim that streaming replicas typically lag by under a second. (not read: from issue text; redirect-only link)
- DeCandia et al., 2007: Dynamo — Amazon's Dynamo paper, the source of the consistent-hashing ring used for sharding. (not read: from issue text; redirect-only link)
- RFC 6585: status 429 — Defines the 429 Too Many Requests status code. (not read: from issue text; redirect-only link)
- Stripe: idempotent requests — Stripe's API docs on sending one idempotency key per operation with every retry. (not read: from issue text; redirect-only link)
- Eric Brewer, 2012: CAP twelve years later — Brewer's essay saying "2 of 3" was misleading and the choice only applies during a partition. (not read: from issue text; redirect-only link)
- Martin Fowler: circuit breaker — The classic write-up of the circuit breaker pattern with open, closed and half-open states. (not read: from issue text; redirect-only link)
- Amazon Builders' Library: timeouts, retries and backoff — Amazon's guidance warning that retries at every layer multiply load. (not read: from issue text; redirect-only link)

## Packages and tools

- [Redis](https://redis.io/) — Shared store for sessions so any server can handle any request. · area: databases-orms
- [nginx](https://nginx.org/) — Web server and load balancer; round robin by default. · area: http-networking
- [PostgreSQL](https://www.postgresql.org/) — Database used for the index and replication measurements (version 16). · area: databases-orms

## Worth learning next

- Implement a token-bucket rate limiter backed by Redis for a multi-instance Node.js API, with Retry-After.
- Idempotency keys for payment webhooks and API retries, with a unique constraint as the final arbiter.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/most-important-system-design-concepts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b383a103e1840)
