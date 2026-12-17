---
title: "System Design Interview: Design a Chat App"
source: "The Coding Gopher"
date: 2026-12-15
topic: system-design
tags: [websockets, real-time, cassandra, fan-out, interview-prep, idempotency]
link: "https://thecodinggopher.substack.com/p/design-a-chat-app"
gmail_thread: "1a2765baca80aaa9"
---

## Summary

An interview-style design of a WhatsApp-style chat system: persistent WebSocket connections to every online device, each message stored once with a per-conversation sequence number, and routing to the gateways where recipients are connected. It covers requirements and capacity numbers (50M daily users, 2B messages a day, about 10M concurrent connections), the architecture, the send path, ordering and multi-device sync, group fan-out, presence, and trade-offs such as reconnect storms and end-to-end encryption.

## Key takeaways

- Order and sync by a server-assigned, per-conversation sequence number, never client timestamps: each device asks for "everything after my last seq", and a pushed message with a jump in seq reveals a gap to fetch.
- Persist before delivering and ack the sender only after the write; real-time push is a latency optimisation and the store is the source of truth.
- A client-generated message id makes retries idempotent, and at-least-once delivery plus client-side dedup gives effectively-once display.
- Keep gateways thin and track `user_id -> [(device_id, gateway_id)]` in a Redis session registry with TTLs; store messages in Cassandra or ScyllaDB partitioned by conversation (plus a time bucket for hot chats) and clustered by seq.
- Store group messages once and fan out only to online members; for huge channels, push only to members with the channel open and show an unread badge to everyone else.
- Presence is a heartbeat plus TTL key, pushed only to users currently looking and debounced so a short network blip doesn't flash offline; drain gateways gradually and use jittered reconnects to avoid storms on deploy.
- Sizing: about 23,000 messages/s average, about 400 GB/day, and roughly 100 gateway boxes at a conservative 100,000 connections each.

## Links

- [System Design Interview: Design a Chat App](https://thecodinggopher.substack.com/p/design-a-chat-app) — The post itself; its links are course promotion only. It walks through requirements, architecture, send path, ordering and sync, group fan-out, presence and trade-offs.

## Packages and tools

- [Redis](https://redis.io/) — Session registry and presence keys with TTLs · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column message store partitioned by conversation · area: databases-orms
- [ScyllaDB](https://www.scylladb.com/) — Cassandra-compatible alternative for the message store · area: databases-orms
- [Apple Push Notification service](https://developer.apple.com/notifications/) — Push delivery for offline iOS devices · area: http-networking
- [Firebase Cloud Messaging](https://firebase.google.com/docs/cloud-messaging) — Push delivery for offline Android devices · area: http-networking

## Worth learning next

- Running WebSocket gateways in Node.js (ws or uWebSockets.js) behind a load balancer
- Per-partition sequence numbers with Kafka as the ordering log
- Signal protocol basics and multi-device key management

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/design-a-chat-app
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2765baca80aaa9)
