---
title: "Push vs. Pull Architecture: Who Controls the Data Flow in Distributed Systems"
source: "The Coding Gopher"
date: 2026-11-04
topic: system-design
tags: [distributed-systems, backpressure, websockets, kafka, webhooks]
link: "https://thecodinggopher.substack.com/p/push-vs-pull-architecture"
---

## Summary

Frames push versus pull as one question, who initiates the data transfer, and shows it as a spectrum of immediacy versus control. Push (WebSockets, SSE, webhooks, pub/sub) gives low latency but makes the producer manage connections, fan-out, backpressure and vanished consumers. Pull (REST, batch jobs, Prometheus scraping, Kafka consumers) is simpler and more resilient but trades freshness for polling cost, and most mature systems combine the two.

## Key takeaways

- Push buys latency at the cost of producer complexity: tracking listeners, handling slow consumers (buffer, drop or throttle), and replaying data to consumers that disconnected.
- Pull removes backpressure because slow consumers simply ask less often, and offline consumers lose nothing, but staleness equals the polling interval.
- Push's hard problem is fan-out; pull's is absorbing many incoming requests, which decades of caching and load balancing already solve, so pull is the usual default.
- Hybrids are the norm: long polling, Kafka (producers push, consumers pull), webhooks backed by a reconciliation polling endpoint, CDNs with push invalidation and pull fetch.
- Decide by cost of delay, size and reliability of the consumer population, update frequency, and delivery guarantees; if offline must not mean data loss, put a durable queue in the middle.

## Worth learning next

- Webhook delivery with retries plus a reconciliation endpoint in a Node.js service.
- Kafka consumer pacing (max.poll.records, pause/resume) as pull-side backpressure.
