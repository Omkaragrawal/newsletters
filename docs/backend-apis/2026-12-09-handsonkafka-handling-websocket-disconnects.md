---
title: "Lesson 83: Handling Disconnects"
source: "Hands On Kafka"
date: 2026-12-09
topic: backend-apis
tags: [websockets, heartbeats, connection-management, idempotency]
link: "https://handsonkafka.substack.com/p/lesson-83-handling-disconnects"
---

## Summary

A lesson from a ride-hailing ("Uber-Lite") course on detecting WebSocket clients that disappear silently. Blocking reads with no timeout never return when a mobile client loses signal or is killed by the OS, so the session lingers in subscription registries for about two hours until Linux TCP keepalive notices. The fix combines bounded reads, application-level PING/PONG heartbeats, and one idempotent cleanup path shared by every disconnect detector.

## Key takeaways

- Clean closes send a CLOSE frame or TCP FIN; silent mobile drops send nothing, and a read with no timeout blocks indefinitely.
- Linux default keepalive takes about 2h11m to detect a dead peer (`tcp_keepalive_time` 7200 s plus probes x interval), far too slow for presence tracking.
- Set a socket read timeout, send PINGs on timeout, treat any inbound frame (not just PONG) as liveness, and declare the session dead after N missed heartbeats.
- Route every detection path (close frame, heartbeat timeout, read error, slow-consumer eviction) to one cleanup method guarded by an atomic compare-and-set so it runs exactly once.
- With a shared Kafka consumer, cleanup means removing the session from the fan-out registry so no work is done for it; there is no per-user consumer to stop.
- Useful metrics: cleanup count by reason, time from last activity to cleanup, and drift between live connections and registry entries (should always be zero).

## Worth learning next

- Heartbeats and dead-connection handling with the Node.js `ws` library (ping/pong, `isAlive` pattern) behind a load balancer.
- Idle timeouts on AWS ALB and NGINX and how they interact with WebSocket heartbeats.
