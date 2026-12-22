---
title: "Day 76: The Thundering Herd - What Happens When 100,000 Clients Reconnect at Once"
source: "Build Discord With Java"
date: 2026-10-07
topic: system-design
tags: [thundering-herd, retries, backoff, websockets, resilience]
link: "https://javatsc.substack.com/p/day-76-the-thundering-herd-what-happens"
gmail_thread: "1a11409c744558a4"
---

## Summary

Part of a series building a Discord-like chat backend in Java. This lesson looks at what happens when a gateway node dies and all its clients reconnect at the same instant, and measures three reconnect strategies (immediate retry, fixed delay, full jitter) against an admission cap on the auth service. The emailed part stops at the start of the Reactor/Flux implementation section (free preview only).

## Key takeaways

- A naive "on disconnect, call connect() again" handler passes every demo and staging test because they never have enough simultaneous clients to form a synchronised wave.
- With 4,000 clients against a cap of 40 concurrent auth calls, immediate retry peaked at 3,010 attempts in one 100 ms window; rejected clients retry at once, so the wave just repeats.
- A fixed 1 s delay can show a lower peak on small herds but drains slowest (19.4 s vs 5.95 s for immediate retry and 4.5 s for full jitter) because failed clients re-synchronise every second.
- Full jitter spreads retries randomly and drained fastest; peak alone is a misleading metric, so also measure total time to reconnect.
- The real damage is downstream: auth/session services sized for steady state see thousands of calls, pools exhaust, latency spikes and client timeouts feed more retries.

## Links

- [Day 76: The Thundering Herd](https://javatsc.substack.com/p/day-76-the-thundering-herd-what-happens) — The post itself; the free part has no outbound links.

## Packages and tools

- [Project Reactor](https://projectreactor.io/) — Reactive library behind Spring WebFlux; the lesson's fix is built on its Flux type (paywalled part). · area: http-networking
- [Spring Boot](https://spring.io/projects/spring-boot) — Java framework whose default reconnect handling the post calls the trap. · area: web-frameworks

## Worth learning next

- Exponential backoff with full jitter in Node.js clients (WebSocket reconnects, Kafka consumers, HTTP retries).
- Server-side admission control and load shedding for auth services during mass reconnects.

## Source

- Issue on the web: https://javatsc.substack.com/p/day-76-the-thundering-herd-what-happens
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11409c744558a4)
