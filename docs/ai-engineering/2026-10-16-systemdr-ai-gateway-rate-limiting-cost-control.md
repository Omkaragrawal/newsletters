---
title: "AI Gateway Patterns: Rate Limiting and Cost Control for LLM APIs"
source: "System Design Roadmap"
date: 2026-10-16
topic: ai-engineering
tags: [llm-gateway, rate-limiting, token-bucket, llm-cost, redis, graceful-degradation]
link: "https://systemdr.systemdrd.com/p/ai-gateway-patterns-rate-limiting"
---

## Summary

The article opens with a team whose LLM summarizer ran up a large bill in one afternoon because a customer's webhook retried every few hundred milliseconds and nothing limited the model calls. It presents an AI gateway as a reverse proxy between application code and model providers with three jobs: limit how fast callers can hit models, track the cost of each call in near real time, and decide what happens when a budget or provider limit is hit. It recommends per-key token buckets charged by actual LLM token count, rejecting over-limit requests locally before they reach the provider, and a cost ledger built from each response's usage metadata. It also covers the scaling and design traps that show up once the gateway is in production.

## Key takeaways

- Use a token bucket rather than a fixed window, which lets a caller double their rate across a window boundary.
- Charge the bucket by LLM tokens, not requests, because a short prompt and a long one cost very different amounts.
- Reject with 429 in the gateway (for example a Redis check) before calling the provider; rejecting after the call means you already paid.
- Keep one bucket per API key, not a global one, or one noisy customer throttles everyone.
- At high volume the Redis check-and-decrement becomes a latency floor; sharding buckets by key hash fixes that but adds distributed-limiter race conditions.
- Record input, output and cached tokens against a price table you maintain, and aggregate by key, team and feature for a live spend view.
- Per-feature budgets let you degrade one runaway feature to a cached or non-LLM fallback instead of switching off the whole gateway.
- Mirror the provider's separate requests-per-minute and tokens-per-minute limits, or you will pass your own check and still be throttled upstream.

## Worth learning next

- Implement a token-weighted token bucket in Node.js with an atomic Redis Lua script, keyed per API key and per feature.
- Design a cost ledger pipeline (for example events to Kafka, aggregated per team) and alerts on spend rate.
