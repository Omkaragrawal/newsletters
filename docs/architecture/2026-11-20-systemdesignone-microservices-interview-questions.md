---
title: "Top 13 Microservices Interview Questions Answered"
source: "System Design One (Neo Kim)"
date: 2026-11-20
topic: architecture
tags: [microservices, interview-prep, saga, api-gateway, rate-limiting]
link: "https://newsletter.systemdesign.one/p/microservices-interview-questions"
---

## Summary

Thirteen common microservices interview questions, each with what a strong answer covers, a likely follow-up and a common mistake. Topics span microservices vs monolith, API gateways, service discovery, database per service, sagas, circuit breakers, service mesh, observability, SOA, bounded contexts, distributed rate limiting and REST design.

## Key takeaways

- Microservices solve team coordination and independent scaling but add network failures, split data (no cross-service transactions) and up-front tooling needs; with five engineers, start with a modular monolith.
- Split services by business capability or bounded context, not technical layers; services that always deploy together belong together.
- Database per service: never read another service's tables; call its API or keep a local event-fed copy, and publish events via a transactional outbox.
- Sagas: local transactions with idempotent, retried compensations and persisted saga state; intermediate states are visible, so mark records "pending".
- Circuit breakers (closed/open/half-open) need timeouts and fallbacks; use failure rate over a sliding window with a minimum call count.
- Distributed rate limiting across gateway instances needs a shared store (Redis); decide fail-open vs fail-closed per endpoint. Use idempotency keys so retried POSTs do not create duplicates.

## Worth learning next

- Transactional outbox and saga orchestration in Node.js (e.g. with Kafka).
- OpenTelemetry tracing with sampling (keep all error and slow traces).
