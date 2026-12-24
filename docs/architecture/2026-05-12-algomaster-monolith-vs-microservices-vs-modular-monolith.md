---
title: "Monolith vs Microservices vs Modular Monoliths"
source: "AlgoMaster"
date: 2026-05-12
topic: architecture
tags: [microservices, modular-monolith, monolith, migration, strangler-fig]
link: "https://blog.algomaster.io/p/monolith-vs-microservices-vs-modular-monoliths"
gmail_thread: "19e1a6143d74aa25"
---

## Summary

A practical comparison of three architectures. A monolith is one codebase, one artifact and usually one database: fast to build and debug, but changes need full redeploys, scaling is all-or-nothing and boundaries erode. Microservices give independent deploys, scaling and tech choices per service, at the cost of network failures, distributed tracing and cross-service consistency (sagas, outbox, idempotency). A modular monolith ships as one unit but splits code by business capability, with each module exposing a public API, hiding internals and owning its schema, enforced by tooling. The post gives rules for choosing and step-by-step migration paths in all three directions.

## Key takeaways

- Start with a monolith (small team, under about 10 engineers, unclear domain); move to a modular monolith when merge conflicts, slow builds and fuzzy ownership appear; move to microservices only for real limits like blocked independent deploys, one module needing 10x scale, or fault isolation.
- In a modular monolith, a module may use another only through its public API; enforce this with architecture tests (ArchUnit, NetArchTest, Packwerk, Spring Modulith), not just folder layout.
- Modules talk via in-process API calls or domain events (for example `OrderPlaced`), which keeps the later extraction path clean.
- Monolith to modular monolith is a refactor, not a rewrite: same pipeline and runtime, move tables into module-owned schemas and fix boundary violations gradually.
- Extract services with the Strangler Fig pattern: start with a low-dependency module (notifications, reporting), keep its API contract, shift traffic gradually, then move its data.
- Consolidating microservices back into a modular monolith is a valid move when services always deploy together or operations eat feature time; Prime Video cut a monitoring service's infra cost by over 90% this way.
- Never start a project with microservices: wrong boundaries are very expensive, and you only learn the right ones by living in the domain.

## Links

- [Prime Video moves a monitoring service to a monolith](https://www.infoq.com/news/2023/05/prime-ec2-ecs-saves-costs) — InfoQ coverage of Prime Video consolidating its distributed serverless audio/video monitoring pipeline into one process, cutting costs by over 90%. (not read: fetch limit)

## Packages and tools

- [ArchUnit](https://github.com/TNG/ArchUnit) — Java library for writing architecture tests that enforce dependency rules. · area: testing
- [NetArchTest](https://github.com/BenMorris/NetArchTest) — .NET library for architecture rule tests. · area: testing
- [Packwerk](https://github.com/Shopify/packwerk) — Shopify's Ruby tool for enforcing package boundaries in a monolith. · area: build-tooling
- [Spring Modulith](https://github.com/spring-projects/spring-modulith) — Spring framework support for building and verifying modular monoliths. · area: web-frameworks

## Worth learning next

- Enforcing module boundaries in a Node.js/TypeScript monorepo (dependency-cruiser, eslint boundaries, Nx module rules).
- Transactional outbox and saga patterns for the first service extraction.
- Strangler Fig routing with an API gateway or feature flags.

## Source

- Issue on the web: https://blog.algomaster.io/p/monolith-vs-microservices-vs-modular-monoliths
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1a6143d74aa25)
