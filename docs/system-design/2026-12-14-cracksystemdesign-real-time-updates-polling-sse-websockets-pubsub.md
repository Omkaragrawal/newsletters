---
title: "Real-time Updates in System Design: Polling, SSE, WebSockets and Pub/Sub"
source: "System Design A to Z"
date: 2026-12-14
topic: system-design
tags: [system-design-interview, real-time, websockets, server-sent-events, pub-sub]
link: "https://cracksystemdesign.substack.com/p/real-time-updates-in-system-design"
gmail_thread: "1a2713a3bba2b244"
---

## Summary

The free opening of a guide to real-time updates, using a live auction page as the example. Its main point is that "push updates to users" is really two separate decisions: how an update travels from server to client, and how it reaches the particular server holding that client's connection. The detailed comparison of techniques is behind the paywall.

## Key takeaways

- Worth reading for the two-hop framing, which keeps real-time designs from mixing up the transport choice with the fan-out choice.
- Plain HTTP is request-response, so the server cannot speak first; something has to keep the client reachable.
- Hop one (server to client): polling, long polling, Server-Sent Events, WebSockets or WebRTC.
- Hop two (source to server): when a bid is written, the server holding a watcher's connection learns about it by polling the database, by hashing users to fixed servers, or through a pub/sub layer.
- Choose each hop on its own and most of the architecture follows.

## Links

- [Real-time Updates in System Design: Polling, SSE, WebSockets and Pub/Sub](https://cracksystemdesign.substack.com/p/real-time-updates-in-system-design) — The post has no outbound links; only the two-problem framing is free, the comparison of techniques is for paid subscribers.

## Worth learning next

- SSE versus WebSockets in Node.js: reconnection, proxies and load balancers, and per-connection memory.
- Redis pub/sub or Kafka as the fan-out layer between writers and connection-holding servers, and how to route a user to the right server.

## Source

- Issue on the web: https://cracksystemdesign.substack.com/p/real-time-updates-in-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2713a3bba2b244)
