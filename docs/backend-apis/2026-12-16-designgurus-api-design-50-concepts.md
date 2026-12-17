---
title: "API Design in 90 Minutes: 50 Concepts From HTTP to Production"
source: "System Design Nuggets"
date: 2026-12-16
topic: backend-apis
tags: [api-design, http, idempotency, rest, status-codes]
link: "https://designgurus.substack.com/p/50-api-concepts-every-backend-engineer"
gmail_thread: "1a27d4f8736da7ea"
---

## Summary

A long guide to 50 API concepts in eight sections, from HTTP and REST basics through design, reliability, performance, security, protocol choices and operations. It opens with a retried mobile order request that charges a card twice even though every component behaved correctly, because the contract never said what happens when the same request arrives twice. Only the first eight concepts (HTTP and REST foundations) are public; the rest is paywalled, so this note covers that part.

## Key takeaways

- The double-order incident is a contract gap, not a bug in any one component: any non-idempotent create endpoint that clients retry needs a defined answer for duplicate requests (the guide's later sections cover idempotency keys).
- Idempotency decides what a client may retry blindly: PUT setting a name five times ends in one state, POST adding an order line five times adds five lines.
- An API is a promise that includes undocumented behaviour (field order, timing), so every change is a contract change whose cost grows with the number of consumers you can't update at once.
- Status codes are part of the interface: 401 is "not authenticated", 403 is "known but not allowed"; 4xx means fix the request, 5xx means a later retry may work. Returning 200 with an error body breaks monitoring, retries and caching.
- Never use GET for side effects (crawlers, prefetchers and browsers repeat GETs), and never put sensitive data in URLs, where it lands in logs and history.
- Statelessness lets any instance serve any request behind a load balancer; state that matters lives in a shared database or cache.

## Links

- [API Design in 90 Minutes: 50 Concepts From HTTP to Production](https://designgurus.substack.com/p/50-api-concepts-every-backend-engineer) — The post itself; public through concept 8 (contracts, statelessness, resources, methods, idempotency, status codes, headers, serialization), with concepts 9 to 50, comparison tables and common mistakes behind the paywall. (not read: paywall)

## Packages and tools

- [Protocol Buffers](https://protobuf.dev/) — Binary schema-based serialization for when JSON's size and lack of schema hurt. · area: http-networking
- [Apache Avro](https://avro.apache.org/) — Binary serialization with schemas, common with Kafka. · area: messaging-queues
- [MessagePack](https://msgpack.org/) — Compact binary alternative to JSON. · area: http-networking

## Worth learning next

- Implement idempotency keys on a Node.js POST endpoint (store key plus response, return the stored response on repeat).
- Standard error bodies with RFC 9457 problem details, and consistent 4xx/5xx mapping for retries.

## Source

- Issue on the web: https://designgurus.substack.com/p/50-api-concepts-every-backend-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27d4f8736da7ea)
