---
title: "I struggled with system design until I learned these 114 concepts (part 3)"
source: "The System Design Newsletter"
date: 2026-03-10
topic: system-design
tags: [webhooks, cqrs, event-sourcing, circuit-breaker, service-discovery, partial]
link: "https://newsletter.systemdesign.one/p/system-design-fundamentals"
gmail_thread: "19cd893ff3726252"
---

## Summary

The third and last part of a paid series explaining 114 system design concepts, each with a plain definition, an analogy, the trade-off and when it matters. This part lists 38 concepts (webhooks, WebRTC, CQRS, event sourcing, service discovery, circuit breaker, bulkhead, strangler fig, backend for frontend, sidecar, service mesh, observability, tracing, correlation IDs, search engines, time-series and vector databases, materialized views, connection pooling, cache stampede, PACELC, RBAC, SSO, Bloom filters, B+ trees, LSM and Merkle trees, HyperLogLog, batch vs stream, ETL, MapReduce, erasure coding), but the free email explains only the first six; the rest is paywalled.

## Key takeaways

- Webhooks replace polling with push, but the receiver owns the hard parts: a public endpoint, signature checks, handling retries while it is down, and duplicate or out-of-order events. Put a queue behind the endpoint and make processing idempotent.
- WebRTC sends media peer to peer after signalling, so it is low latency and cheap on servers, but it is hard to get right, needs a TURN relay when direct connections fail, and is blocked on some corporate networks; managed services (Twilio, Agora) save you running signalling and TURN.
- CQRS splits a write model from one or more read models that are usually eventually consistent and fed by events; it pays off only when read and write loads or shapes differ a lot, and is overkill for plain CRUD.
- Event sourcing stores every change as an immutable event and rebuilds state by replay; you gain audit history and new projections from old data, but fixes need compensating events, current state needs projections or snapshots, and event schema evolution is hard.
- Service discovery (Consul, etcd, Eureka) lets instances register and be looked up instead of hard-coded IPs, at the cost of health checks, a critical dependency and possibly stale cached entries.
- A circuit breaker moves from closed to open after a failure threshold, fails fast while open, then lets a few trial requests through when half-open; it stops cascading failures but needs tuned thresholds and monitoring of open circuits.

## Packages and tools

- [Consul](https://github.com/hashicorp/consul) — Service registry and discovery with health checks and a service mesh. · area: devops-infra
- [etcd](https://github.com/etcd-io/etcd) — Distributed key-value store used for service discovery and Kubernetes state. · area: devops-infra
- [Eureka](https://github.com/Netflix/eureka) — Netflix's REST-based service registry for mid-tier load balancing and failover. · area: devops-infra
- [Resilience4j](https://github.com/resilience4j/resilience4j) — Java fault-tolerance library with circuit breaker, bulkhead, retry and rate limiter. · area: http-networking
- [Polly](https://github.com/App-vNext/Polly) — .NET resilience library for retries, circuit breakers and timeouts. · area: http-networking
- [Eraser](https://www.eraser.io/) — Diagramming tool used for the post's block diagrams. · area: utilities

## Worth learning next

- Idempotent webhook consumers in Node.js: signature verification, a dedupe key, then hand-off to Kafka or SQS.
- The opossum circuit breaker for Node.js and how to tune thresholds for a flaky downstream.
- When CQRS plus event sourcing is worth it for a financial ledger versus a single transactional model.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/system-design-fundamentals
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd893ff3726252)
