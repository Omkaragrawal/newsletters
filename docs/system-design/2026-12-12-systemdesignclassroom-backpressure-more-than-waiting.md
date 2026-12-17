---
title: "Backpressure Is More Than Waiting"
source: "System Design Classroom"
date: 2026-12-12
topic: system-design
tags: [backpressure, load-shedding, bounded-queues, retries, cascading-failure]
link: "https://newsletter.systemdesignclassroom.com/p/backpressure-is-a-decision-not-a-wait"
gmail_thread: "1a26a49a269a5853"
---

## Summary

A practical guide arguing that backpressure is about deciding what to reject, drop, protect and who to tell, not just making producers wait. It opens with how a 4-minute database slowdown became a 40-minute outage through an unbounded in-memory queue and client retries, then covers sizing queues from a wait budget, signalling upstream, retry discipline, adaptive concurrency limits, dropping expired work, priority shedding and what to monitor.

## Key takeaways

- Size a queue from the wait you can afford, not from memory: limit ≈ drain rate × queue-time budget. At 500/s with a 200 ms budget that is 100 items, far smaller than most people guess.
- An unbounded queue turns a slowdown into an outage: workers slowed 20x, the queue grew about 450 items/s, clients timed out and retried, the process ran out of memory, and the restart triggered a retry stampede.
- Retries multiply across layers: three layers each retrying 3 times means up to 4 × 4 × 4 = 64 hits on the struggling service. Retry at one layer only, honour Retry-After, use exponential backoff with full jitter, cap retries with a budget (for example 10% of traffic), and only retry idempotent work.
- Fail fast with 503 + Retry-After when the service is out of capacity (429 is for one caller over its limit); return 202 with a job id when acceptance and processing are separate stages, and put a durable queue or outbox behind the admission check.
- Scaling consumers is the most common wrong move when the bottleneck is a shared database or rate-limited API: it adds contention, not throughput.
- Monitor the age of the oldest item, not just depth; drop request-scoped work whose deadline has passed; shed low-criticality traffic first using labels set in trusted code; prefer adaptive concurrency limits (Netflix concurrency-limits, Envoy adaptive concurrency) over static limits that go stale when drain rate drops.

## Links

- [Handling Overload, Google SRE book](https://sre.google/sre-book/handling-overload/) — Chapter on per-request criticality, client-side throttling and shedding the least important traffic first. (not read: from issue text)
- [Addressing Cascading Failures, Google SRE book](https://sre.google/sre-book/addressing-cascading-failures/) — Chapter on how overload spreads and the role of retries, queues and deadlines. (not read: from issue text)
- [Performance Under Load (Netflix)](https://netflixtechblog.medium.com/performance-under-load-3e6fa9a60581) — Netflix's write-up on replacing hand-tuned limits with TCP-inspired adaptive concurrency limits. (not read: from issue text)
- [Envoy adaptive concurrency filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/adaptive_concurrency_filter) — Proxy filter using a gradient controller against a measured minimum RTT, rejecting over-limit requests with 503. (not read: from issue text)
- [Exponential Backoff and Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — Simulation showing why jittered backoff spreads retries and reduces total work. (not read: from issue text)
- [Timeouts, retries, and backoff with jitter (Amazon Builders' Library)](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) — Amazon's guidance on retrying at one layer, retry budgets and idempotent APIs. (not read: from issue text)

## Packages and tools

- [Netflix concurrency-limits](https://github.com/Netflix/concurrency-limits) — Java library of adaptive concurrency algorithms (Vegas, Gradient, AIMD) · area: http-networking
- [Envoy](https://www.envoyproxy.io) — Proxy whose adaptive concurrency filter adds backpressure without code changes · area: http-networking
- [FastAPI](https://fastapi.tiangolo.com) — Framework of the admission-control example using a bounded asyncio queue · area: web-frameworks

## Worth learning next

- Implement the same admission check in a Node.js service: a bounded in-process queue with fast 503 + Retry-After, then move it behind an outbox table.
- Kafka consumer-side backpressure (`max.poll.records`, pause/resume) and why lag protects consumers but doesn't slow producers.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/backpressure-is-a-decision-not-a-wait
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26a49a269a5853)
