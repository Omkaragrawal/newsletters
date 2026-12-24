---
title: "The 53 Concepts for Highly Effective Mobile System Design"
source: "System Design One"
date: 2026-03-25
topic: system-design
tags: [mobile, offline-first, idempotency, http-caching, cache-invalidation, retries]
link: "https://newsletter.systemdesign.one/p/mobile-system-design"
gmail_thread: "19d25b8ec07eee78"
---

## Summary

Part 1 of a three-part series by guest author Shefali Jangid on how mobile apps work under the hood, covering 19 of the 53 promised concepts in three groups: networking and real-time communication, caching and offline, and storage and data. Each concept gets what it is, a real example, trade-offs and why it matters on phones, where networks drop, batteries drain and the OS kills background work. Much of it is backend-relevant: real-time delivery options, API styles, retries with backoff and jitter, idempotency keys, batching, resumable uploads, HTTP caching, cache invalidation, local schema design, migrations and pagination.

## Key takeaways

- Retries need exponential backoff plus jitter (1s, 2s, 4s, 8s + random), and a circuit breaker to stop after repeated failures; otherwise thousands of clients reconnecting after an outage form a thundering herd that knocks the server over again.
- Make mutating endpoints idempotent: the client generates an `Idempotency-Key` (UUID) before sending, stores it locally so a retry after a crash reuses it, and the server keeps keys and responses for about 24 hours and returns the stored response on a repeat. This is how Stripe prevents double charges.
- Pick the lightest real-time channel: push (APNs/FCM) when the app is closed, polling for dashboards, long polling or SSE (one-way, auto-reconnect via `EventSource`) for server-to-client streams, WebSockets only for true two-way low-latency needs, with heartbeats, reconnects and closing on background.
- Push delivery is not guaranteed and payloads are small; always resync on app open. Silent pushes can wake the app to prefetch data.
- Batch requests and trim payloads: each request wakes the phone's radio, so a 50-100 ms batching window and compression (gzip/Brotli) or binary formats save latency and battery; batched calls need per-operation error handling.
- HTTP caching does a lot for free: `Cache-Control: max-age=60, stale-while-revalidate=300` shows cached data instantly while refreshing, and an ETag with `If-None-Match` turns a 200 KB response into a body-less 304.
- Match cache invalidation to the data: TTL for listings, event-driven invalidation for prices and inventory, stale-while-revalidate for feeds, versioned or hashed URLs for static assets. Never give frequently changing data an infinite TTL.
- Large uploads should be resumable: create an upload session, send chunks, and on failure ask the server for the last received offset instead of restarting.
- On-device data favours denormalised schemas for fast list reads, indexes on lookup columns (a missing one turned a 1 ms query into 500 ms), batched writes in one transaction, and step-by-step additive migrations (v1 to v5 runs every step); if a migration fails, reset and re-download rather than crash on launch.
- Thick clients (local storage, background sync) work offline; keep sensitive logic like payments, pricing and fraud checks on the server.

## Links

- [Apple Push Notification service](https://developer.apple.com/documentation/usernotifications) — Apple's service that delivers notifications to iOS devices over one OS-managed connection; summary from the issue. (not read: fetch limit)
- [Firebase Cloud Messaging](https://firebase.google.com/docs/cloud-messaging) — Google's equivalent push service for Android; summary from the issue. (not read: fetch limit)
- [EventSource API](https://developer.mozilla.org/en-US/docs/Web/API/EventSource) — The browser API for Server-Sent Events, with automatic reconnection. (not read: fetch limit)
- [NWPathMonitor](https://developer.apple.com/documentation/network/nwpathmonitor) — iOS API that notifies an app when network reachability changes, instead of polling for connectivity. (not read: fetch limit)
- [ConnectivityManager](https://developer.android.com/reference/android/net/ConnectivityManager) — Android's API for observing network state changes. (not read: fetch limit)
- [BlurHash](https://blurha.sh/) — Compact encoding of a blurred image placeholder shown while the full image loads. (not read: fetch limit)

## Packages and tools

- [SQLite](https://www.sqlite.org/) — The embedded database most mobile apps use for local storage · area: databases-orms
- [Room](https://developer.android.com/training/data-storage/room) — Android persistence library that requires an explicit migration for every schema version · area: databases-orms
- [SDWebImage](https://github.com/SDWebImage/SDWebImage) — iOS image loader with a memory plus disk cache · area: frontend-ui
- [Kingfisher](https://github.com/onevcat/Kingfisher) — Swift image downloading and two-layer caching library · area: frontend-ui
- [BlurHash](https://github.com/woltapp/blurhash) — Image placeholder encoding for progressive loading · area: frontend-ui
- [Cloudinary](https://cloudinary.com/) — Media CDN that resizes and converts images from URL parameters · area: devops-infra
- [Imgix](https://imgix.com/) — Real-time image processing and CDN via URL parameters · area: devops-infra

## Worth learning next

- Implement idempotency keys in a Node.js API (a middleware plus a Redis or Postgres table of key, request hash and stored response with a TTL), including what to do when the same key arrives with a different body.
- Add `ETag`/`If-None-Match` and `Cache-Control` with `stale-while-revalidate` to a read-heavy endpoint and measure the bandwidth saved.
- Compare SSE, WebSockets and long polling for a notification feature behind a load balancer (sticky sessions, connection limits, reconnect storms).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/mobile-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d25b8ec07eee78)
