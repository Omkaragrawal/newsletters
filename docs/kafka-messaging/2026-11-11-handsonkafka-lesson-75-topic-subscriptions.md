---
title: "Lesson 75: Topic Subscriptions"
source: "Hands On Kafka"
date: 2026-11-11
topic: kafka-messaging
tags: [pub-sub, websockets, stomp, authorization, memory-leaks]
link: "https://handsonkafka.substack.com/p/lesson-75-topic-subscriptions"
---

## Summary

Part of an "Uber-lite" course, this lesson reuses a WebSocket/STOMP subscription registry built for shared geo-cell topics and applies it to per-rider private topics. That change in what a destination means exposes two real bugs: any client can subscribe to another rider's private topic, and the registry leaks memory because empty destination keys are never removed. The lesson fixes both and adds replay-on-subscribe with an explicit staleness flag.

## Key takeaways

- A destination string is just a routing key; once topics represent one user's private data, subscribe must be authorized against the session's identity (reject with a STOMP ERROR frame on mismatch).
- Separate the enforcement point from authentication: check subscription against claimed identity now, harden the identity (e.g. signed token) later without changing the check.
- Per-user topics make key cardinality grow with every user ever connected; failing to delete empty subscriber sets is an unbounded-cache leak.
- Use an atomic remove-if-empty (`ConcurrentHashMap.compute()` returning null) so cleanup cannot race a concurrent subscribe on the same key.
- On subscribe, replay the last known state from an in-memory cache and tag it `stale: true` past a freshness threshold, so clients can tell fresh from cached data. This is best-effort, not durable delivery.
- Monitor destination count vs active connections: monotonic growth with flat active users means the leak regressed; any sustained unauthorized-subscribe rate needs investigation.

## Worth learning next

- Authorizing WebSocket/Socket.IO room joins in Node.js against JWT claims.
- Backpressure for slow WebSocket consumers (the next lesson in the series).
