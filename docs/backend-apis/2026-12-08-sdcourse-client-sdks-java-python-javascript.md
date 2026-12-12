---
title: "Day 88: Client SDKs for Java, Python and JavaScript"
source: "System Design Course (sdcourse)"
date: 2026-12-08
topic: backend-apis
tags: [sdk-design, retries, idempotency, batching, backpressure]
link: "https://sdcourse.substack.com/p/day-88-client-sdks-for-java-python"
gmail_thread: "1a254e9ad93e1bb3"
---

## Summary

Part of a course building a distributed log platform: this lesson designs zero-dependency client SDKs for Java, Python and Node that sit in front of an ingest gateway. It argues SDK code is the most dangerous code you ship because buggy versions live in customer containers for years. The lesson covers non-blocking logging, batching with linger, fleet-friendly retries with a retry budget, three-layer idempotency, and a shared conformance suite.

## Key takeaways

- `log()` must never block the caller: push into a bounded queue and drop (with a `droppedBufferFull` counter) when full; blocking spreads your outage, unbounded buffers cause OOM kills.
- Batch at 200 events or 1 s linger (Kafka's `linger.ms` one layer up): 50k events/s becomes 250 requests/s.
- Retry only 408, 409, 429 and 5xx (except 501) plus transport errors; use full-jitter backoff `uniform(0, min(cap, base * 2^n))` and treat `Retry-After` as a hard floor.
- A client-wide retry budget (500 tokens, retry costs 5 or 10 after timeout, success refunds 1) caps outage amplification near 1x instead of 4x.
- Idempotency in three layers: identical bytes under one `Idempotency-Key`, a gateway fingerprint in Redis (`IN_FLIGHT`/`DONE`, 422 on same key with a different body), and per-event UUIDs with `INSERT ... ON CONFLICT DO NOTHING`.
- Never re-chunk a batch between retries; without the fingerprint check the new events silently vanish as a "replay".
- For a two-endpoint API, hand-written clients held to one JSON conformance suite beat OpenAPI codegen, which cannot express retry semantics.

## Links

- [Exponential Backoff And Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — Marc Brooker's 2015 AWS post showing that plain exponential backoff leaves contending clients bunched up, while adding jitter (full jitter in particular) cuts total work and completion time, which is why AWS SDKs use it.
- [Handling Overload (Google SRE book)](https://sre.google/sre-book/handling-overload/) — The SRE book chapter that caps retries at three attempts per request and keeps retries under about 10% of a client's requests, which bounds retry-driven load growth to roughly 1.1x.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Its linger.ms batching idea is reused in the SDKs · area: messaging-queues
- [Redis](https://redis.io) — Stores the gateway's idempotency fingerprints · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Deduplicates events with INSERT ... ON CONFLICT DO NOTHING · area: databases-orms
- [OpenAPI](https://www.openapis.org) — API description format whose code generators the lesson rejects for this two-endpoint API · area: build-tooling

## Worth learning next

- Implementing a retry budget and full-jitter backoff in a Node.js HTTP client (e.g. around `undici`).
- Idempotency-key storage patterns in Redis for payment or webhook APIs.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-88-client-sdks-for-java-python
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a254e9ad93e1bb3)
