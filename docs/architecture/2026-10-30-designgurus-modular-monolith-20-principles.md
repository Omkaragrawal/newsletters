---
title: "Modular Monolith Architecture: 20 Principles for Keeping Modules Independent"
source: "System Design Nuggets"
date: 2026-10-30
topic: architecture
tags: [modular-monolith, monolith, microservices, architecture]
link: "https://designgurus.substack.com/p/how-to-build-a-modular-monolith-20"
gmail_thread: "1a18c93d089e20dc"
---

## Summary

The guide argues that most teams should start with a modular monolith. It keeps a monolith's simple deployment, transactional consistency and fast iteration, and gives you the clear domains and later extractability of a well-designed distributed system. Shopify, Stack Overflow and Basecamp are given as teams that chose this on purpose. The point is that a modular monolith without enforced boundaries is "just a monolith with extra folders", and the post lists rules that make the boundaries real. The email copy ends at Principle 6, so these notes cover the architecture and module-boundary principles.

## Key takeaways

- Fixing a wrong boundary between modules is a day of moving files and updating imports. Between microservices it takes weeks of API changes, data migrations and deploy sequencing, so learn the domain inside a monolith first.
- Extract a service only for a concrete reason: a team blocked by others' release cadence, a component scaling 10x faster than the rest, or a workload needing a different stack. Expected future scale is not enough.
- Every entity has exactly one owning module that creates, changes and deletes it and enforces its invariants. If ownership is disputed, the module boundaries need more domain analysis.
- Give each module its own database schema and a DB user that can reach only that schema, so a cross-module query fails at the database, not just in code review. Cross-module joins are given up on purpose.
- Modules talk only through one explicit public API file. That makes internals free to change and doubles as documentation of what the module offers.
- Actively hide internals (TypeScript exports, Python `__all__`/underscores, Java package-private), and back this with architecture tests that fail the build on boundary violations, because leaked internals turn into accidental APIs.
- Organise code vertically by business feature (orders, payments), each with its own controller, service and repository, not horizontally by technical layer.

## Links

- [Modular Monolith Architecture: 20 Principles for Keeping Modules Independent](https://designgurus.substack.com/p/how-to-build-a-modular-monolith-20) — The article itself, which has no outbound content links. It argues for starting with a modular monolith and sets out principles on boundaries, data ownership, schema-per-module persistence, explicit module APIs and hidden internals; the free part ends at the principle on organising code by business feature.

## Packages and tools

- [Ruby on Rails](https://rubyonrails.org/) — Web framework behind the Shopify and Basecamp monoliths the article holds up as deliberate, successful choices · area: web-frameworks

## Worth learning next

- Enforcing module boundaries in a Node.js/TypeScript monorepo: package `exports` fields, ESLint import-boundary rules and dependency-cruiser checks in CI.
- Moving from in-process module calls to events (outbox pattern plus Kafka) when one module is later extracted as a service.
- Schema-per-module setups in PostgreSQL (separate schemas and roles) and how they map to one database per service later.

## Source

- Issue on the web: https://designgurus.substack.com/p/how-to-build-a-modular-monolith-20
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18c93d089e20dc)
