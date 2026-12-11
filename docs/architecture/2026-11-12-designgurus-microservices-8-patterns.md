---
title: "Microservices in System Design: 8 Patterns and When to Use Them"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-12
topic: architecture
tags: [microservices, api-gateway, service-discovery, circuit-breaker, resilience]
link: "https://designgurus.substack.com/p/8-microservices-design-patterns-every"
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

## Worth learning next

- Circuit breakers and bulkheads in Node.js (e.g. opossum) around HTTP and DB clients.
- Saga and outbox patterns for cross-service transactions with Kafka.
