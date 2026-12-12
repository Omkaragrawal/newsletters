---
title: "Polling vs WebSockets vs SSE"
source: "System Design From Scratch"
date: 2026-11-08
topic: backend-apis
tags: [websockets, sse, polling, real-time]
link: "https://systemdesignfromscratch.org/p/polling-vs-websockets-vs-sse"
gmail_thread: "1a1b82357e1e8b5d"
---

## Summary

Using a live news feed as the example, the post compares four ways to push fresh data to clients. Short polling is simple and cache-friendly but wastes requests and adds latency up to the poll interval. Long polling holds each request open until data arrives or a timeout, giving near real-time updates at the cost of many idle server connections. WebSockets upgrade to a persistent bi-directional connection suited to chat, while Server-Sent Events stream one-way updates over a plain HTTP GET with built-in browser reconnection.

## Key takeaways

- Short polling: easy to build and cache at a proxy, but most responses are empty and updates arrive late by up to one interval.
- Long polling: fewer requests and faster delivery, but held connections tie up server threads and can cause resource contention.
- WebSockets: one socket for both directions with low per-message overhead, but you must handle reconnects, heartbeats and lose standard HTTP caching.
- SSE: one-way server-to-client streaming over HTTP, lighter than WebSockets, with native reconnection and message parsing in browsers.
- Pick by direction and frequency of updates: one-way feeds rarely need WebSockets.

## Links

- [Polling vs WebSockets vs SSE](https://systemdesignfromscratch.org/p/polling-vs-websockets-vs-sse) — The post itself, which has no outbound references: it compares short polling, long polling, WebSockets and Server-Sent Events for a live news feed, listing the pros and cons of each and ending with a pick-by-requirements rule. Its only other links are the author's book and a companion Hindi video whose address could not be resolved without a tracking redirect.

## Worth learning next

- Implement an SSE endpoint in Node.js (Express or Fastify) and test reconnect with `Last-Event-ID`.
- Study how to scale WebSocket or SSE connections behind a load balancer on Kubernetes (sticky sessions, idle timeouts, Redis pub/sub fan-out).

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/polling-vs-websockets-vs-sse
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b82357e1e8b5d)
