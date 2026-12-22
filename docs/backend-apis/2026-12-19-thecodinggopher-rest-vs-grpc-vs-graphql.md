---
title: "REST vs gRPC vs GraphQL"
source: "The Coding Gopher"
date: 2026-12-19
topic: backend-apis
tags: [rest, grpc, graphql, api-design, http-caching, n-plus-one]
link: "https://thecodinggopher.substack.com/p/rest-vs-grpc-vs-graphql"
gmail_thread: "1a28af5b72d104db"
---

## Summary

A comparison of three API styles: REST models a system as resources over HTTP, gRPC as functions defined in .proto files, and GraphQL as a typed graph that clients query. The post shows what each looks like on the wire, where each one hurts (REST round trips, gRPC in browsers, GraphQL N+1, caching and query cost) and gives a choice by client type: third parties, internal services, or your own UIs.

## Key takeaways

- Choose by who the client is: REST for public third-party APIs, gRPC for internal service-to-service calls, GraphQL for one backend serving many frontends with different data needs. A common mix is gRPC inside and a REST or GraphQL layer at the edge.
- REST's strength is that it is plain HTTP: every tool understands it and GET responses cache with Cache-Control and ETag at every layer. Its cost is over- and under-fetching, extra round trips per screen, and decisions on naming, pagination, errors and versioning that drift unless an OpenAPI spec pins them.
- gRPC gives binary protobuf (field numbers, no field names on the wire), HTTP/2 multiplexing, four streaming modes and deadlines and cancellation that propagate downstream; but payloads aren't human-readable (use grpcurl), browsers need gRPC-Web plus a proxy like Envoy, and HTTP caching doesn't apply.
- Protobuf compatibility rule: never reuse or renumber a field; adding a new field number is safe because old clients ignore it.
- GraphQL moves complexity to the server: per-field resolvers cause N+1 queries (fix with per-request DataLoader batching), POSTs to one URL defeat CDN caching (persisted queries over GET help), nested queries need depth and cost limits, and 200 OK with an errors array hides failures from status-code monitoring.
- GraphQL evolves by adding fields and marking old ones @deprecated; since the server sees which fields clients request, it can tell when a deprecated field is unused and safe to remove.

## Links

- [REST vs gRPC vs GraphQL](https://thecodinggopher.substack.com/p/rest-vs-grpc-vs-graphql) — The post itself (its only other links are course promotions): wire formats, failure points and a when-to-use guide for the three API styles.

## Packages and tools

- [gRPC](https://grpc.io/) — RPC framework with .proto contracts, code-generated clients and servers, HTTP/2 and streaming. · area: http-networking
- [Protocol Buffers](https://protobuf.dev/) — Binary serialization format used by gRPC; fields are identified by number. · area: data-validation
- [grpcurl](https://github.com/fullstorydev/grpcurl) — Command-line client for calling gRPC services, the curl equivalent for binary payloads. · area: cli-terminal
- [gRPC-Web](https://github.com/grpc/grpc-web) — Browser-compatible gRPC variant that needs a translating proxy. · area: http-networking
- [Envoy](https://www.envoyproxy.io/) — Proxy commonly used to bridge gRPC-Web from browsers to gRPC services. · area: http-networking
- [GraphQL](https://graphql.org/) — Query language and typed schema with a single endpoint and client-shaped responses. · area: web-frameworks
- [dataloader](https://www.npmjs.com/package/dataloader) — Per-request batching and caching layer that fixes GraphQL's N+1 resolver problem. · area: databases-orms
- [OpenAPI](https://www.openapis.org/) — Specification format for REST APIs that pins down contracts and enables client generation. · area: build-tooling

## Worth learning next

- Build one internal gRPC service in Node.js (@grpc/grpc-js) with deadlines, and compare payload size and latency against the same JSON REST endpoint.
- GraphQL hardening: DataLoader, query depth and cost limits, persisted queries.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/rest-vs-grpc-vs-graphql
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28af5b72d104db)
