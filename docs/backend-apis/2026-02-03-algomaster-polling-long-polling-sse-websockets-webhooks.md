---
title: "Polling vs. Long Polling vs. SSE vs. WebSockets vs. Webhooks"
source: "AlgoMaster"
date: 2026-02-03
topic: backend-apis
tags: [polling, long-polling, sse, websockets, webhooks, real-time]
link: "https://blog.algomaster.io/p/polling-vs-long-polling-vs-sse-vs-websockets-webhooks"
gmail_thread: "19c21abc88b90404"
---

## Summary

A comparison of the five main ways a server tells a client or another system that new data exists. For each of polling, long polling, Server-Sent Events, WebSockets and webhooks it explains the flow, gives a concrete example (weather dashboard, chat, stock ticker, Slack-style chat, Stripe payments), lists pros and cons and says when to use it. It ends with four questions for picking one: who talks to whom, how fast updates must arrive, what infrastructure constraints exist, and how much complexity you can afford.

## Key takeaways

- Polling is stateless and trivial but trades latency against wasted requests (10,000 clients polling every second is 10,000 req/s even when nothing changes); fine for slow-changing data like weather.
- Long polling holds the request until data arrives or a timeout (typically about 30 seconds) and the client reconnects at once; near real-time over plain HTTP, but each waiting client holds a connection and timeout races are tricky.
- SSE streams text events one way over a long-lived HTTP connection; the browser's `EventSource` reconnects automatically and sends `Last-Event-ID` so the server can replay missed events. Watch the ~6 connections per domain limit on HTTP/1.1 (HTTP/2 multiplexes).
- WebSockets upgrade HTTP (101 Switching Protocols) to a bidirectional framed protocol with as little as 2 bytes of framing and binary support, but stateful connections need sticky sessions or a pub/sub layer to scale, plus your own heartbeats and reconnects.
- Webhooks are server-to-server "reverse APIs": verify the HMAC signature with a constant-time compare, make handlers idempotent because providers retry with backoff, and queue work since there is no backpressure.
- Rule of thumb: server to server, webhooks; one-way server to browser, SSE; truly bidirectional or millisecond latency, WebSockets; minutes of delay acceptable, polling.

## Packages and tools

- [Stripe webhooks](https://docs.stripe.com/webhooks) — Stripe's event delivery to your endpoint, the example used for signature verification and retries. · area: http-networking
- [ngrok](https://ngrok.com) — Tunnel that exposes a local server publicly, needed to receive webhooks during local development. · area: devops-infra

## Worth learning next

- Scaling WebSocket or SSE fan-out across Node.js instances with Redis pub/sub or Kafka.
- Idempotent webhook handlers: storing event IDs, at-least-once delivery and replay.

## Source

- Issue on the web: https://blog.algomaster.io/p/polling-vs-long-polling-vs-sse-vs-websockets-webhooks
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c21abc88b90404)
