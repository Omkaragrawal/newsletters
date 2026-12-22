---
title: "Real-Time Communication Patterns for System Design Interviews"
source: "AlgoMaster"
date: 2026-09-24
topic: backend-apis
tags: [websockets, sse, long-polling, webhooks, real-time]
link: "https://blog.algomaster.io/p/real-time-communication-patterns"
gmail_thread: "1a0d36da60ab7485"
---

## Summary

Compares four ways to deliver updates as they happen: long polling, Server-Sent Events, WebSockets and webhooks. It explains how each works on the wire, where it fits, and its costs, with extra detail on making webhooks reliable (retries, idempotent handlers, HMAC signatures with timestamps).

## Key takeaways

- Make webhook handlers idempotent: record each event ID and skip repeats, with the check and write in one transaction or behind a unique constraint, because providers retry and a lost 200 OK causes duplicates.
- Verify webhooks with an HMAC of the payload using a shared secret, and include a timestamp in the signed data to reject replays.
- Long polling works everywhere over plain HTTP but costs a full request per update and has a gap between requests; send a cursor (last event ID) to avoid missing events.
- SSE keeps one HTTP connection open for server-to-client events, reconnects automatically via EventSource and resumes with Last-Event-ID; it is the usual way to stream LLM output.
- WebSockets upgrade an HTTP request (101 Switching Protocols) into a two-way connection with small frames, for chat, games and collaborative editing.
- WebSockets at scale need a pub/sub layer to route events to the server that holds a user's connection, plus dead-connection detection and graceful draining on deploy.

## Links

- [Real-Time Communication Patterns](https://blog.algomaster.io/p/real-time-communication-patterns) — The full article with diagrams (not read: from issue text).
- Long Polling, SSE, WebSockets and Webhooks deep dives — Section links in the email are redirect links only (not read: from issue text).

## Packages and tools

- [EventSource API](https://developer.mozilla.org/en-US/docs/Web/API/EventSource) — Browser API for consuming Server-Sent Events · area: http-networking

## Worth learning next

- Add signature verification, timestamp checks and an event-ID unique constraint to a payment webhook handler.
- Scale WebSockets across Node.js instances with Redis pub/sub.

## Source

- Issue on the web: https://blog.algomaster.io/p/real-time-communication-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d36da60ab7485)
