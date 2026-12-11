---
title: "Design a Distributed Rate Limiter"
source: "The Coding Gopher"
date: 2026-11-10
topic: system-design
tags: [rate-limiting, redis, token-bucket, api-gateway]
link: "https://thecodinggopher.substack.com/p/rate-limiter-distributed-design"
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

## Worth learning next
- Implement the token bucket Lua script with ioredis in a Node.js middleware and load-test it with several instances.
- Compare this with API gateway throttling on AWS (rate plus burst) and with Kubernetes ingress rate-limit annotations.
