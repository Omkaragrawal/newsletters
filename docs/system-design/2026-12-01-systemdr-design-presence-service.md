---
title: "Design a Presence Service - Walkthrough"
source: "System Design Interview Roadmap (systemdr)"
date: 2026-12-01
topic: system-design
tags: [system-design-interview, redis, heartbeats, ttl, fan-out, real-time]
link: "https://systemdr.systemdrd.com/p/design-a-presence-service-walkthrough"
gmail_thread: "1a22fa9155eb29a5"
---

## Summary

An interview walkthrough for the presence (online/offline) subsystem of a messaging product at 500M users. The public part covers the core design: one Redis key per user with a TTL that heartbeats keep refreshing, so offline is detected by expiry rather than by an explicit signal. It then states the fan-out problem: each status change has to reach every contact who is also online. The fan-out strategy, scaling, failure modes and follow-ups are behind the paywall.

## Key takeaways

- Model presence as a TTL lease: `presence:{user_id}` → `{status, last_seen, server_id}` with `EX 60`, refreshed by a client heartbeat every 30 seconds.
- TTL expiry handles crashes and network loss for free: no explicit "went offline" event is needed, graceful or not.
- Heartbeat interval at half the TTL tolerates one missed beat before a user flips offline.
- Store `server_id` with the status so pushes can be routed to the gateway that holds the user's WebSocket.
- The cost is fan-out, not storage: a user with 500 contacts, 50 of them online, triggers 50 WebSocket pushes per change, and only online contacts need to be told.
- Fan-out strategy and failure handling: not available (paywall).

## Links

- [Design a Presence Service - Walkthrough](https://systemdr.systemdrd.com/p/design-a-presence-service-walkthrough) — The post; only the probe, the Redis/heartbeat design and the fan-out problem are public (not read: paywall for the rest).

## Packages and tools

- [Redis](https://redis.io/) — In-memory store used for per-user presence keys with TTL · area: databases-orms

## Worth learning next

- Fan-out on write vs on read for presence and typing indicators; batching and debouncing status flaps.
- WebSocket gateway routing and connection registries in a Node.js cluster.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-a-presence-service-walkthrough
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22fa9155eb29a5)
