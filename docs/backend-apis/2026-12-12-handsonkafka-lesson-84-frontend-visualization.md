---
title: "Lesson 84: Frontend Visualization"
source: "Hands On Kafka"
date: 2026-12-12
topic: backend-apis
tags: [websockets, frontend, memory-leaks, real-time, staleness]
link: "https://handsonkafka.substack.com/p/lesson-84-frontend-visualization"
gmail_thread: "1a268848a64157c6"
---

## Summary

Lesson 84 of the Uber-Lite course closes Module 6 (WebSockets and backpressure) by putting a Leaflet.js map on top of the backend built in Lessons 73-83: raw WebSocket framing, a STOMP broker, the Kafka-to-WebSocket bridge, buffers, flow control, coalescing and disconnect detection. The free part explains why the naive frontend leaks and stutters; the design of the fix is for paid subscribers.

## Key takeaways

- Never create a new map marker per message: Leaflet backs each marker with a DOM node, so one 30-minute ride at 1 update per second leaves about 1,800 orphaned elements costing layout and paint on every pan or zoom, which is real jank on mobile.
- Keep one persistent marker per driver and update it, the frontend mirror of the backend leaks fixed earlier (unbounded subscription registries, phantom sessions).
- Updating position with `setLatLng()` on 1-second snapshots makes cars jump; interpolate motion between updates (the lesson uses CSS transitions) since the server deliberately throttles to 1 Hz.
- Staleness must survive to the screen: a replayed `stale: true` update has to look visibly different from a live one, or the backend work that set the flag is wasted.

## Links

- [Lesson 84: Frontend Visualization](https://handsonkafka.substack.com/p/lesson-84-frontend-visualization) — The lesson itself; the free part covers the context and the naive approach's leak and teleporting problems, and the persistent-marker, interpolation and staleness design is behind the paywall. (not read: paywall)
- [Uber-Lite: Architecting High Scale (series page)](https://handsonkafka.substack.com/s/uber-lite-architecting-high-scale/) — Index of the course lessons that built the backend this map consumes. (not read: from issue text)

## Packages and tools

- [Leaflet](https://leafletjs.com) — JavaScript map library used to render driver positions · area: frontend-ui
- [STOMP](https://stomp.github.io) — Text messaging protocol the course's hand-rolled broker speaks over WebSockets · area: messaging-queues

## Worth learning next

- Client-side reconciliation of real-time streams: keyed state per entity, interpolation, and showing stale or reconnecting states.
- Profiling DOM and memory growth in the browser (heap snapshots) for long-lived WebSocket pages.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-84-frontend-visualization
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a268848a64157c6)
