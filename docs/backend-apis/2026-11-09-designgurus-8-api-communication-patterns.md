---
title: "Beyond REST: 8 API Communication Patterns and Their Trade-offs"
source: "System Design Nuggets"
date: 2026-11-09
topic: backend-apis
tags: [rest, grpc, graphql, webhooks, api-design]
link: "https://designgurus.substack.com/p/8-api-communication-patterns-every"
---

## Summary
The article frames every integration around three questions: who initiates, who waits, and what happens when the other side is down. It then covers eight communication patterns as a problem, a mechanism and a trade-off. The email includes the full treatment of REST, gRPC and GraphQL and cuts off as webhooks begin; the remaining patterns (SSE, WebSockets, message queues and others) are on the web version.

## Key takeaways
- REST: stateless requests scale horizontally; retry 5xx and 429 but not 4xx; PUT and DELETE are idempotent while POST needs an idempotency key; use cursor pagination and ETags.
- Every client call needs a timeout, because a blocking caller inherits the latency of a slow dependency.
- gRPC: protobuf over HTTP/2 gives compact payloads, typed contracts, four streaming shapes, and deadline propagation down a call chain.
- gRPC's long-lived HTTP/2 connections pin traffic to one backend, so use client-side balancing or a service mesh; never reuse protobuf field numbers.
- GraphQL fetches exactly the fields a screen needs in one round trip, but brings N+1 resolver calls (fix with DataLoader), query cost limits, harder HTTP caching and per-field authorization.
- A thin GraphQL layer over REST or gRPC services is a common architecture for many client types.

## Worth learning next
- Add idempotency keys to POST endpoints in a Node.js API and test safe client retries.
- Try gRPC between two Node.js services on Kubernetes and observe how connection pinning affects load balancing.
