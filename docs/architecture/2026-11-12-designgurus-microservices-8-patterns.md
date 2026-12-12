---
title: "Microservices in System Design: 8 Patterns and When to Use Them"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-12
topic: architecture
tags: [microservices, api-gateway, service-discovery, circuit-breaker, resilience]
link: "https://designgurus.substack.com/p/8-microservices-design-patterns-every"
gmail_thread: "1a1d051c6f79d2ac"
---

## Summary

Presents eight microservice patterns (API gateway, service discovery, circuit breaker, saga, CQRS, event sourcing, database per service, strangler fig) as problem-and-solution pairs, arguing you should only apply a pattern if you can name the failure it prevents. The email version covers the first three in depth: the gateway, discovery models and the circuit breaker with its companion defences.

## Key takeaways

- Splitting a monolith moves complexity into the network: function calls become remote calls that time out, one transaction becomes several.
- API gateway: one entry point for routing, edge auth (pass identity downstream as trusted headers), rate limits, protocol translation (REST/GraphQL out, gRPC in), aggregation and TLS. Use a BFF per client type; keep business logic out and replicate it since it is on every request's path.
- Service discovery: self-registration with heartbeats (Eureka, Consul) vs platform registration (Kubernetes endpoints); client-side lookup saves a hop, server-side lookup keeps clients simple. Cache registry results but retry on a different instance.
- Circuit breaker states: closed (count failures over a rolling window), open (fail fast with a fallback once e.g. 50% of 20 calls fail), half-open (trial calls after cooldown).
- Pair breakers with timeouts shorter than the caller's deadline, bulkheads (separate pools per dependency), retries with exponential backoff + jitter only for idempotent calls under a retry budget, and deliberate fallbacks.
- A fallback that silently returns wrong data can be worse than an error; tune thresholds to avoid flapping.

## Links

- [Microservices in System Design: 8 Patterns and When to Use Them](https://designgurus.substack.com/p/8-microservices-design-patterns-every) — The post itself. The free part covers the API gateway, service discovery and the circuit breaker; saga, CQRS, event sourcing, database per service and strangler fig are for paid subscribers, and the post cites no outside sources.

## Packages and tools

- [Kong](https://konghq.com/) — API gateway built on NGINX; named as a gateway option · area: http-networking
- [Envoy](https://www.envoyproxy.io/) — High-performance L7 proxy used as gateway and service-mesh sidecar; named as a gateway option · area: http-networking
- [NGINX](https://nginx.org/) — Web server and reverse proxy; named as a gateway option · area: http-networking
- [Traefik](https://traefik.io/traefik/) — Cloud-native reverse proxy and ingress controller; named as a gateway option · area: http-networking
- [Eureka](https://github.com/Netflix/eureka) — Netflix service registry; example of self-registration with heartbeats · area: devops-infra
- [Consul](https://www.consul.io/) — HashiCorp service discovery and configuration tool; example of self-registration · area: devops-infra
- [etcd](https://etcd.io/) — Distributed key-value store; named as a registry backend · area: devops-infra
- [Kubernetes](https://kubernetes.io/) — Container orchestration platform; its endpoints are the example of platform-managed service registration · area: devops-infra
- [Resilience4j](https://github.com/resilience4j/resilience4j) — Java fault-tolerance library with circuit breakers, retries and bulkheads · area: utilities
- [Polly](https://github.com/App-vNext/Polly) — .NET resilience library for retries, circuit breakers and timeouts · area: utilities
- [Istio](https://istio.io/) — Service mesh that can apply circuit breaking, retries and mTLS outside application code · area: devops-infra
- [gRPC](https://grpc.io/) — RPC framework using Protocol Buffers over HTTP/2; named as the internal protocol a gateway translates to · area: http-networking
- [GraphQL](https://graphql.org/) — Query language and runtime for APIs where the client picks the fields; named as one of the external API styles a gateway can expose · area: http-networking

## Worth learning next

- Circuit breakers and bulkheads in Node.js (e.g. opossum) around HTTP and DB clients.
- Saga and outbox patterns for cross-service transactions with Kafka.

## Source

- Issue on the web: https://designgurus.substack.com/p/8-microservices-design-patterns-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d051c6f79d2ac)
