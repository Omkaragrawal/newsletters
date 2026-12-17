---
title: "Lesson 82: Rate Limiting"
source: "Hands On Kafka"
date: 2026-12-05
topic: kafka-messaging
tags: [rate-limiting, token-bucket, websockets, backpressure, real-time]
link: "https://handsonkafka.substack.com/p/lesson-82-rate-limiting"
gmail_thread: "1a2447807f70c17c"
---

## Summary

Lesson 82 of the Uber-Lite course (Module 6: WebSockets and backpressure) adds output throttling in front of the per-connection WebSocket session even when the server has capacity to spare. Driver phones report GPS at 5-10 Hz but a person watching a map marker can't perceive more than about 1 Hz, so forwarding every ping wastes CPU and syscalls. The design is a per-session token bucket with coalesce-to-latest; the implementation details are paid.

## Key takeaways

- Throttle for waste, not just overload: forwarding a 10 Hz GPS feed raw costs 10x the frame encoding and `write()` syscalls per tracked ride for zero visible benefit.
- Per-session token bucket with coalesce-to-latest: when no token is available, keep only the newest location and send it on the next token, dropping intermediate pings.
- Throttling makes staleness a designed property: at 1 update/s the rider's marker can lag the driver by up to a second; say so rather than hide it.
- If the same data is served through a query API, report "time since GPS ping" and "time since last push to this rider" separately, because throttling makes them differ on purpose.
- Wasteful designs are easy to miss when nothing fails; measure per-connection frame rates, not just errors.
- Bucket parameters, flush timer and code: not available (paywall).

## Links

- [Lesson 82: Rate Limiting](https://handsonkafka.substack.com/p/lesson-82-rate-limiting) — The lesson; context, the naive forward-everything approach and the chosen pattern are public (not read: paywall for the rest).
- [Uber-Lite: Architecting High-Scale Geo-Spatial Matchmaking Systems](https://handsonkafka.substack.com/s/uber-lite-architecting-high-scale/) — The course section this lesson belongs to (not read: from issue text).

## Worth learning next

- Coalescing and conflation for real-time feeds (latest-value caches, throttled WebSocket pushes in Node.js).
- Token bucket vs leaky bucket for output shaping per connection.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-82-rate-limiting
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2447807f70c17c)
