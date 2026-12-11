---
title: "429s, Webhook Storms, and the Wrong Fix"
source: "System Design Classroom"
date: 2026-11-05
topic: backend-apis
tags: [rate-limiting, webhooks, concurrency, queueing-theory, token-bucket]
link: "https://newsletter.systemdesignclassroom.com/p/429s-webhook-storms-and-the-wrong-fix"
---

## Summary

A webhook-driven LLM ticket summarizer hit a wall of 429s from its provider when a customer imported 4,000 tickets while editing live ones. The quick fix, a rate limit, made the errors disappear by silently dropping most of the work. The post breaks the "spike" into four traffic shapes and matches each to a different flow-control tool: debounce, rate limit, throttle and concurrency cap.

## Key takeaways

- Before adding any limit, write down what happens to the excess work: drop it (rate limit), delay it (throttle), cap in-flight work (concurrency limit), or merge it (debounce).
- Repeated edits to one ticket should be debounced per ticket ID; "requests per minute" quotas call for a throttle; slow upstreams call for a concurrency cap; per-tenant caps give fairness.
- Little's Law: in-flight work = arrival rate x latency, so a 500/min throttle with 20 s calls still means about 167 concurrent calls; slow metered APIs usually need both throttle and concurrency limits.
- Leave headroom under provider quotas for retries and bursts (e.g. throttle at 400/min for a 500/min limit), and remember providers also cap tokens per minute.
- Pitfalls: debounce can starve under constant edits (use a max timeout and load fresh state), throttles hide overload as growing backlog (alert on backlog age, cancel stale runs), and fixed windows leak double bursts at the edges (token bucket/GCRA smooths this).

## Worth learning next

- Implement per-key debounce, a token-bucket throttle and a semaphore around LLM calls in a Node.js worker (e.g. BullMQ with Redis).
- Track backlog age and in-flight counts as metrics for Kafka or queue-based consumers.
