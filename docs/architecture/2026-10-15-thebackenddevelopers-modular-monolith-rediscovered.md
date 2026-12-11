---
title: "The Modular Monolith: Rediscovering the Simple Backend Architecture"
source: "The Backend Developers"
date: 2026-10-15
topic: architecture
tags: [modular-monolith, monolith, microservices, domain-modelling, trade-offs]
link: "https://thebackenddevelopers.substack.com/p/the-modular-monolith-rediscovering"
---

## Summary

The issue argues that many teams adopted microservices without the scale or discipline to benefit, and that the modular monolith is the better default for most backends. A modular monolith is one deployable application split into modules along domain boundaries, where each module owns its logic and data and other modules can only call its public interface. This keeps in-process calls, single-pipeline deploys and ACID transactions across modules while keeping the clean boundaries microservices promised. The author stresses that the pattern only works if boundaries are enforced by tooling, shows a Django example using service classes and plain ID columns instead of cross-module foreign keys, and recommends extracting a service only when a measured need appears.

## Key takeaways

- Splitting a system into services does not fix weak boundaries; it just makes boundary violations slower and harder to debug.
- Build modules around bounded contexts (orders, customers, payments), each owning its own tables and exposing only a service interface.
- Store references to other modules' entities as plain IDs, not foreign keys, so a module can later move to its own database without schema surgery.
- Keep the shared kernel (config, logging, auth helpers) small; shared code is where boundaries leak.
- Enforce boundaries mechanically: Spring Modulith checks module rules at build time, and in other stacks a lint rule or test that forbids cross-module imports does the job.
- You give up independent scaling, deployment and release cadence per team; extract a module to a service only when one of those becomes a real, measured need.
- NestJS modules give Node.js teams a natural structure for this pattern.

## Worth learning next

- Structure a NestJS or Fastify service as a modular monolith and add an ESLint import-boundary rule (e.g. eslint-plugin-boundaries) to block cross-module imports.
- Learn how to extract a module later, replacing in-process calls with HTTP or Kafka events and the transactional outbox pattern.
