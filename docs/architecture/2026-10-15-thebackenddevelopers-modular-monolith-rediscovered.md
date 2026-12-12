---
title: "The Modular Monolith: Rediscovering the Simple Backend Architecture"
source: "The Backend Developers"
date: 2026-10-15
topic: architecture
tags: [modular-monolith, monolith, microservices, domain-modelling, trade-offs]
link: "https://thebackenddevelopers.substack.com/p/the-modular-monolith-rediscovering"
gmail_thread: "1a13bb397b58a632"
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

## Links

- [Microservices Killer: Modular Monolithic Architecture](https://medium.com/design-microservices-architecture-with-patterns/microservices-killer-modular-monolithic-architecture-ac83814f6862) — Mehmet Ozkaya's explainer on splitting one deployable app into loosely coupled modules with their own logic and optionally their own schema, weighing gains in encapsulation and team autonomy against the loss of independent scaling and deployment, and pitching it as a stepping stone to microservices.
- [Modular Monolith Architecture in .NET - Complete Guide](https://milanjovanovic.tech/blog/modular-monolith-architecture-dotnet) — A hub guide that defines the modular monolith as one deployment with business boundaries enforced in code, linking to pieces on boundaries, data isolation, module communication, testing and migration. It advises extracting a module only when a measured need such as independent scaling or team ownership justifies it.
- [What Is a Modular Monolith?](https://www.geeksforgeeks.org/system-design/what-is-a-modular-monolith/) — A GeeksforGeeks primer on the modular monolith: one deployable codebase organised into loosely coupled domain modules, compared with classic monoliths and microservices, with its principles, benefits, challenges and company examples such as Shopify.
- [Modular Monolith: A Primer](https://www.kamilgrzybek.com/blog/posts/modular-monolith-primer) — Argues that "monolith" only describes a single deployment unit and says nothing about design quality. A modular monolith is that unit organised into independent, business-oriented modules with encapsulated, well-defined interfaces.
- [What Is a Modular Monolith and How Does It Combine the Best of Both Architectural Worlds](https://www.softwareseni.com/what-is-a-modular-monolith-and-how-does-it-combine-the-best-of-both-architectural-worlds/) — Explains how a modular monolith keeps single-unit deployment, in-process calls and simple transactions while enforcing internal module boundaries, notes those boundaries rely on tooling and review, and suggests it suits teams of about 10 to 50 developers.
- [What Is a Modular Monolith?](https://www.jrebel.com/blog/what-is-a-modular-monolith) — A 2020 JRebel blog post arguing that modular design improves reuse, dependency organisation and observability in enterprise Java apps, and contrasting it with microservices' independent deployment and scaling.
- [Modular Monolith Architecture](https://bytecraftlabs.com/modular-monolith-architecture/) — ByteCraft Labs' overview of packaging one deployable app as modules with clear interfaces, when it suits startups and small teams without the operational maturity for microservices, and practices such as strict boundaries and Domain-Driven Design.
- [Understanding Modular Monolithic Architecture](https://www.linkedin.com/pulse/understanding-modular-monolithic-architecture-guide-kishor-naik-s67gf) — A LinkedIn guide to the pattern, cited for general background. (summary from the article)
- [Monolithic Architecture in 2025: Smart Choice or Legacy Trap?](https://medium.com/@erickzanetti/monolithic-architecture-in-2025-smart-choice-or-legacy-trap-1fb023217884) — Erick Zanetti weighs the monolith's simpler development, testing and deployment against its scaling and complexity limits, shows a sample TypeScript layout using DDD and Clean Architecture, and argues a well-built modular monolith can last for years.
- [How to Keep Your Data Boundaries Intact in a Modular Monolith](https://milanjovanovic.tech/blog/how-to-keep-your-data-boundaries-intact-in-a-modular-monolith) — Shows how to enforce module boundaries in the database: one PostgreSQL schema per module, a login role with rights only on that schema, and a separate EF Core DbContext per module. Cross-module reads go through read-only views, public APIs or event-driven read models instead of cross-schema joins.
- [Microservices vs Monolith: Decision Framework for 2025](https://wojciechowski.app/en/articles/microservices-vs-monolith-2025) — Michał Wojciechowski's framework for choosing between microservices and a monolith by team size, domain complexity, scaling needs and readiness, recommending you start with a modular monolith and split services out with the Strangler Pattern only when needed.
- [Modular Monolith Architecture with .NET](https://abp.io/architecture/modular-monolith) — ABP's guide to modular monoliths in .NET, covering module boundaries, shared versus separate databases, monorepo versus multirepo layouts and communication through integration services and events, then presenting the ABP Framework as the tooling.
- [Modular Monoliths: The Architecture Pattern We Don't Talk Enough About](https://backendengineeringadventures.substack.com/p/modular-monoliths-the-architecture) — The first of Bianca Rosa's five-part series, showing how to organise a Python project into feature modules such as orders and payments that talk only through service interfaces, and where to place each module's routes.
- [Behold the Modular Monolith: The Architecture Balancing Simplicity and Scalability](https://dev.to/naveens16/behold-the-modular-monolith-the-architecture-balancing-simplicity-and-scalability-2d4) — A DEV post comparing the modular monolith with classic monoliths and microservices, highlighting in-process calls and transactional consistency, and recommending per-module schemas, enforced dependency direction and event-driven communication so modules can be extracted later.
- [Modular Monolithic Design Patterns: Build Maintainable, Scalable Systems](https://medium.com/@vansh.khandelwal06/modular-monolithic-design-patterns-build-maintainable-scalable-systems-d37b1dd9a8c7) — Cited for design patterns used inside modular monoliths. (summary from the article)

## Packages and tools

- [Django](https://www.djangoproject.com/) — Python web framework used for the article's example of modules with service classes and ID-only cross-module references. · area: web-frameworks
- [Spring Modulith](https://spring.io/projects/spring-modulith) — Spring project that verifies module boundaries at build time and documents module structure. · area: web-frameworks
- [NestJS](https://www.npmjs.com/package/@nestjs/core) — Node.js framework whose module system fits the modular monolith pattern. · area: web-frameworks
- [ASP.NET Core](https://dotnet.microsoft.com/en-us/apps/aspnet) — .NET web framework, mentioned alongside .NET modular monolith guides. · area: web-frameworks
- [Kubernetes](https://kubernetes.io/) — Container orchestrator, mentioned as part of the operational overhead microservices bring. · area: devops-infra
- [Redis](https://redis.io/) — In-memory data store, mentioned as shared infrastructure in the comparison. · area: databases-orms

## Worth learning next

- Structure a NestJS or Fastify service as a modular monolith and add an ESLint import-boundary rule (e.g. eslint-plugin-boundaries) to block cross-module imports.
- Learn how to extract a module later, replacing in-process calls with HTTP or Kafka events and the transactional outbox pattern.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/the-modular-monolith-rediscovering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13bb397b58a632)
