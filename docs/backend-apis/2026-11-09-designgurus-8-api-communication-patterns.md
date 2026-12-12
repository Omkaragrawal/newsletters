---
title: "Beyond REST: 8 API Communication Patterns and Their Trade-offs"
source: "System Design Nuggets"
date: 2026-11-09
topic: backend-apis
tags: [rest, grpc, graphql, webhooks, api-design]
link: "https://designgurus.substack.com/p/8-api-communication-patterns-every"
gmail_thread: "1a1c0c3b2c8cbd8c"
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

## Links

- [Beyond REST: 8 API Communication Patterns and Their Trade-offs](https://designgurus.substack.com/p/8-api-communication-patterns-every) — The post itself. The free part covers request-response REST, gRPC and GraphQL in full and stops at the start of webhooks; SSE, WebSockets, message queues and the rest are for paid subscribers, and the post cites no outside sources.

## Packages and tools

- [gRPC](https://grpc.io/) — RPC framework using Protocol Buffers over HTTP/2; covered for typed contracts, streaming modes, deadline propagation and HTTP/2 connection pinning · area: http-networking
- [Protocol Buffers](https://protobuf.dev/) — Google's compact binary serialization format and schema language used by gRPC; the post warns never to reuse field numbers · area: http-networking
- [gRPC-Web](https://github.com/grpc/grpc-web) — Lets browser clients call gRPC services through a proxy; mentioned in the gRPC section for browser clients · area: http-networking
- [GraphQL](https://graphql.org/) — Query language and runtime for APIs where the client picks the fields; covered for single-round-trip fetching, N+1 resolvers, query cost limits and per-field authorization · area: http-networking
- [dataloader](https://www.npmjs.com/package/dataloader) — Batches and caches per-request lookups, the usual fix for N+1 resolver or ORM calls; named as the fix for GraphQL N+1 resolver calls · area: utilities
- [curl](https://curl.se/) — Command-line HTTP client; mentioned in the REST section · area: cli-terminal

## Worth learning next
- Add idempotency keys to POST endpoints in a Node.js API and test safe client retries.
- Try gRPC between two Node.js services on Kubernetes and observe how connection pinning affects load balancing.

## Source

- Issue on the web: https://designgurus.substack.com/p/8-api-communication-patterns-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c0c3b2c8cbd8c)
