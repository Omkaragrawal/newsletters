---
title: "Lesson 75: Topic Subscriptions"
source: "Hands On Kafka"
date: 2026-11-11
topic: kafka-messaging
tags: [pub-sub, websockets, stomp, authorization, memory-leaks]
link: "https://handsonkafka.substack.com/p/lesson-75-topic-subscriptions"
gmail_thread: "1a1c8df91e06e3dc"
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

## Links

- [Lesson 75 Uber-Lite source code](https://github.com/sysdr/uber-lite-p/tree/main/lesson75/uber-lite-lesson75) — The lesson's companion project, with the authorization check on subscribe, the atomic empty-key cleanup and the replay-on-subscribe cache, plus a `verify.sh` script. (not read: failed)
- [Lesson 75 working demo video](https://www.youtube.com/watch?v=f-_JxAVlIxE) — A recorded run showing unauthorized subscriptions rejected, destination counts staying flat and stale-flagged replays. (not read: failed)

## Packages and tools

- [STOMP](https://stomp.github.io) — Simple text messaging protocol; the course runs a hand-rolled STOMP broker over WebSockets with `CONNECT`, `SUBSCRIBE` and `ERROR` frames. · area: http-networking
- [ConcurrentHashMap](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html) — Java concurrent map; returning null from `compute()` removes an empty key atomically. · area: utilities
- [OpenJDK (Java 21)](https://openjdk.org) — Java runtime; the lessons run with Java 21 and the `--enable-preview` flag. · area: runtime
- [Apache Maven](https://maven.apache.org) — Java build tool; the lesson builds and runs modules with `mvn`. · area: build-tooling
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra

## Worth learning next

- Authorizing WebSocket/Socket.IO room joins in Node.js against JWT claims.
- Backpressure for slow WebSocket consumers (the next lesson in the series).

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-75-topic-subscriptions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c8df91e06e3dc)
