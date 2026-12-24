---
title: "A Guide to Async Patterns in API Design"
source: "ByteByteGo"
date: 2026-05-21
topic: backend-apis
tags: [api-design, async, webhooks, websockets, server-sent-events, polling]
link: "https://blog.bytebytego.com/p/a-guide-to-async-patterns-in-api"
gmail_thread: "19e4b2c16d61a2bf"
---

## Summary

A ByteByteGo guide to what you reach for when plain request-response stops fitting. The free part explains the four situations where a single HTTP request and response falls short and names the eight async patterns the article goes on to compare: short polling, long polling, server-sent events, WebSockets, webhooks, async APIs with status polling, message queues and GraphQL subscriptions. Only the introduction is free; the per-pattern walkthrough is for paid subscribers.

## Key takeaways

- Request-response breaks down in four cases: work too slow for one request, events that happen on the server's schedule, continuous two-way interaction, and messages that must outlive the moment they were sent. Name which case you are in before picking a pattern.
- Slow work maps to async APIs with status polling (202 Accepted plus a status URL) or a queue; server-scheduled events map to webhooks, SSE or long polling; continuous interaction maps to WebSockets or GraphQL subscriptions; durable messages map to message queues.
- All eight patterns share one goal, extending what a single HTTP exchange can do, so they combine well: for example a queue behind the API with a webhook or SSE to report completion.

## Links

- [A Guide to Async Patterns in API Design](https://blog.bytebytego.com/p/a-guide-to-async-patterns-in-api) — Full article; the page itself confirms only the introduction and the list of eight patterns are free. (not read: paywall)

## Worth learning next

- Implement the 202 Accepted + status endpoint pattern in a Node.js service, with a BullMQ or Kafka worker behind it and a webhook on completion.
- Compare SSE and WebSockets for one-way server pushes (proxies, reconnection, HTTP/2 multiplexing).
- Webhook reliability: signing, retries with backoff, idempotency keys on the receiver.

## Source

- Issue on the web: https://blog.bytebytego.com/p/a-guide-to-async-patterns-in-api
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e4b2c16d61a2bf)
