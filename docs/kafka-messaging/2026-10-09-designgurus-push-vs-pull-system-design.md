---
title: "Push vs Pull: The Trade-offs You Should Explain in a System Design Interview"
source: "System Design Nuggets"
date: 2026-10-09
topic: kafka-messaging
tags: [push-vs-pull, kafka, long-polling, backpressure, system-design-interview]
link: "https://designgurus.substack.com/p/push-vs-pull-in-system-design-how"
gmail_thread: "1a120f1ff5a51c51"
---

## Summary

A first-principles comparison of push and pull data delivery, starting from 10,000 users waiting for a shipping notification. The email covers the pull side in depth (polling, long polling, Kafka's fetch model and why Kafka chose pull) and stops as it starts on backpressure; push, hybrids and interview framing are in the rest of the post.

## Key takeaways

- Push gives seconds-level latency but the server must track who wants what, handle offline clients and absorb fan-out spikes; pull needs none of that but costs constant background traffic (10,000 clients every 30 s = 333 req/s with nothing new) and up to one interval of delay.
- A polling interval is a fixed latency floor; shrinking it multiplies empty requests (1 s polling across 10,000 clients is 10,000 req/s).
- Long polling holds the request open until data arrives or a timeout, giving near-real-time delivery with fewer requests, at the cost of one open socket per client (tune file descriptors and async I/O).
- Kafka consumers pull with `FetchRequest` (offset, `maxBytes`, `minBytes`, `maxWaitMs`), which is long polling that batches small trickles into bigger responses.
- Kafka chose pull because the broker can't know each consumer's capacity; with pull a slow consumer just falls behind and catches up, so backpressure is implicit.

## Links

- [Push vs Pull in System Design](https://designgurus.substack.com/p/push-vs-pull-in-system-design-how) — The post itself; the email has no outbound content links.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Pull-based log whose fetch parameters implement efficient long polling. · area: messaging-queues

## Worth learning next

- Tuning `fetch.min.bytes` / `fetch.max.wait.ms` (or KafkaJS `minBytes`/`maxWaitTimeInMs`) for latency vs throughput.
- When to pick SSE/WebSockets push over polling for order-status style updates in a Node.js API.

## Source

- Issue on the web: https://designgurus.substack.com/p/push-vs-pull-in-system-design-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a120f1ff5a51c51)
