---
title: "Lesson 63: Local vs. Remote Queries — The In-Process Fast Path"
source: "Hands On Kafka"
date: 2026-09-25
topic: kafka-messaging
tags: [kafka-streams, interactive-queries, latency, connection-pooling]
link: "https://handsonkafka.substack.com/p/lesson-63-local-vs-remote-queries"
gmail_thread: "1a0d7b4cabf3d532"
---

## Summary

A lesson in the Uber-Lite Kafka Streams course on interactive queries. The previous lesson's router sends every key lookup to the instance that owns it, but it always goes over HTTP, even when the owner is the instance handling the request. This lesson names that self-inflicted latency tax and sets up a locality-aware fast path that reads the local state store directly. Free preview only: the email ends before the architecture section.

## Key takeaways

- With 24 partitions spread over 3 instances behind a round-robin load balancer, about a third of point lookups hit the instance that already owns the key.
- Routing those through HTTP to its own address still costs serialisation, a loopback socket and JSON parsing (roughly 200-400 µs each), and at 3,000+ req/s the HTTP client's connection pool and ephemeral ports become contention points.
- In scatter-gather prefix queries the coordinator even calls its own endpoint as one fan-out leg, competing with real remote legs for the same timeout budget.
- Check whether `queryMetadataForKey()` returns your own advertised host and, if so, read the `ReadOnlyKeyValueStore` in-process; the gain grows as you add instances.

## Links

- [Lesson 63: Local vs. Remote Queries](https://handsonkafka.substack.com/p/lesson-63-local-vs-remote-queries) — The lesson itself (paywalled after the problem statement).

## Worth learning next

- Kafka Streams interactive queries and `KeyQueryMetadata`, including standby replicas and lag-aware reads.
- The same "short-circuit when local" pattern for any sharded service, such as consistent-hashing caches.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-63-local-vs-remote-queries
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d7b4cabf3d532)
