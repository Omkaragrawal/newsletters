---
title: "Design a Distributed Rate Limiter"
source: "The Coding Gopher"
date: 2026-11-10
topic: system-design
tags: [rate-limiting, redis, token-bucket, api-gateway]
link: "https://thecodinggopher.substack.com/p/rate-limiter-distributed-design"
gmail_thread: "1a1c21ebd0a9b0ec"
---

## Summary
The post treats a distributed rate limiter as two problems: picking an algorithm and keeping one shared count correct across many gateways. It compares fixed windows, sliding window logs, sliding window counters and token buckets, then makes the token bucket distributed with Redis and an atomic Lua script. It finishes with the details interviewers probe: Redis outages, hot keys, latency at extreme scale, response headers and where the limiter should sit.

## Key takeaways
- Fixed windows are cheap but allow double the limit around a window boundary; sliding window counters fix this with two integers per key.
- Token bucket allows short bursts while enforcing an average rate, with refills computed lazily from the last timestamp; it is the common production choice.
- Read-modify-write (GET, check, SET) races across gateways; run the check-and-update as one Redis Lua script via EVALSHA.
- Use Redis's own TIME inside the script to avoid clock skew between gateways, and hash-tag keys so each user's bucket lives on one cluster shard.
- Decide per rule whether to fail open (general API limits) or fail closed (login attempts) when Redis is slow or down, and put a short timeout on the call.
- Return 429 with Retry-After and remaining-quota headers, and enforce limits at the gateway before any expensive work.

## Links

- [Design a Distributed Rate Limiter](https://thecodinggopher.substack.com/p/rate-limiter-distributed-design) — The article itself, which has no outbound content links: it compares fixed windows, sliding logs, sliding counters and token buckets, then makes a token bucket shared across gateways with an atomic Redis Lua script and covers outages, hot keys and headers.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store holding the shared counters; the post uses INCR, sorted sets, hashes, TIME and EVALSHA, and hash-tagged keys in Redis Cluster · area: databases-orms
- [Lua](https://www.lua.org/) — Scripting language for the Redis script that checks and refills the token bucket atomically · area: utilities
- [Amazon API Gateway](https://aws.amazon.com/api-gateway/) — Managed API gateway whose throttling (a rate plus a burst) is cited as a real token bucket · area: devops-infra
- [Cloudflare](https://www.cloudflare.com/) — Edge network cited for measuring how rarely the sliding-window-counter approximation gets a request wrong · area: security

## Worth learning next
- Implement the token bucket Lua script with ioredis in a Node.js middleware and load-test it with several instances.
- Compare this with API gateway throttling on AWS (rate plus burst) and with Kubernetes ingress rate-limit annotations.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/rate-limiter-distributed-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c21ebd0a9b0ec)
