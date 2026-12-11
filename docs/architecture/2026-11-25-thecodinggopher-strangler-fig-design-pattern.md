---
title: "The Strangler Fig Design Pattern"
source: "The Coding Gopher"
date: 2026-11-25
topic: architecture
tags: [strangler-fig, legacy-migration, microservices, cdc, refactoring]
link: "https://thecodinggopher.substack.com/p/the-strangler-fig-pattern"
---

## Summary

Explains why big-bang rewrites of critical legacy systems fail and how the Strangler Fig pattern replaces them incrementally: put a routing facade in front of the legacy system, move one slice at a time, verify each slice against real traffic, and delete the old path as you go. It spends most time on the hard part, data ownership, and on when the pattern does not fit.

## Key takeaways

- Rewrites fail because the old code is an unreadable spec of years of edge cases, the target keeps moving, value only arrives at the end, and the cutover is one large untested bet.
- Step one is a transparent facade (gateway, reverse proxy, in-app router) with every route still pointing at legacy; verify latency, error semantics and auth are unchanged.
- Pick the first slice for clean boundaries and small blast radius (read-only and reporting endpoints), run it in shadow comparing outputs, then shift traffic 1% to 10% to 50% to 100% by percentage, cohort or tenant.
- Delete the old path once 100% has held through a full business cycle; a half-finished migration is worse than either endpoint.
- Data options in order of preference: single owner with reads through its API, change data capture (Debezium or outbox) into the new store, and dual-write only briefly with a drift-alerting reconciliation job. Decide entity ownership before writing code.
- Related tools: anti-corruption layer to keep legacy models out of the new design, and branch by abstraction for in-process seams behind a feature flag.

## Worth learning next

- Debezium CDC and the transactional outbox pattern with Kafka.
- Shadow traffic and response diffing in a Node.js gateway (Scientist-style experiments).
