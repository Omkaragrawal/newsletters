---
title: "A Detailed Guide to API Composition Techniques"
source: "ByteByteGo"
date: 2026-08-13
topic: backend-apis
tags: [api-design, api-gateway, graphql, microservices, latency]
link: "https://blog.bytebytego.com/p/a-detailed-guide-to-api-composition"
gmail_thread: "19ffbc3d2a6d1a14"
---

## Summary

A ByteByteGo deep dive on API composition: merging data from several services into the one response a screen needs. The free part sets up the problem with a screen that shows a profile, recent orders, delivery status and recommendations from four services, lists where the merge can run (in the app, on a server, at the CDN edge, or inside one service) and explains why an extra server hop usually makes the screen faster. The rest, covering client-side composition, over- and under-fetching, gateways, Backends for Frontends, GraphQL, edge composition, caching, versioning and ownership, is for paid subscribers.

## Key takeaways

- Composing on a server near the services usually beats composing on the phone: one slow mobile round trip (hundreds of ms) plus four in-datacenter calls (fractions of a ms) is far cheaper than four mobile round trips.
- Where the merge runs decides more than latency: how the screen behaves when one of the four services is down, how much of the response can be cached, and which team must approve a change before it ships.
- Composition is needed in every system where data is split across services, so pick its home deliberately (API gateway, BFF, GraphQL layer or edge) rather than letting each client do it.

## Links

- [A Detailed Guide to API Composition Techniques](https://blog.bytebytego.com/p/a-detailed-guide-to-api-composition) — Full article; the page itself shows only the introduction and the table of contents free (composition vs aggregation vs orchestration, gateways, BFF, GraphQL, edge composition, availability and caching, versioning, ownership). (not read: paywall)

## Worth learning next

- Build a small Backend for Frontend in Node.js (Fastify or Hono) that fans out to several services in parallel with timeouts and partial-response fallbacks.
- Compare a GraphQL gateway (federation) with a REST BFF for one mobile screen: caching, error handling and team ownership.
- Patterns for degraded responses when one downstream service is unavailable (defaults, cached data, circuit breakers).

## Source

- Issue on the web: https://blog.bytebytego.com/p/a-detailed-guide-to-api-composition
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ffbc3d2a6d1a14)
