---
title: "10 Software Architecture Patterns and When to Use Each"
source: "System Design Nuggets"
date: 2026-10-13
topic: architecture
tags: [architecture-patterns, microservices, modular-monolith, cqrs, event-driven, layered-architecture]
link: "https://designgurus.substack.com/p/10-software-architecture-patterns"
---

## Summary

A reference guide arguing that each architecture pattern exists to solve a specific recurring problem, so you should know the problem, mechanism, cost and the signal that justifies it. The emailed part covers layered (n-tier), monolithic (including the modular monolith), microservices, event-driven, CQRS and the start of hexagonal architecture, each with an interview-style example answer.

## Key takeaways

- Layered: presentation -> business logic -> data access, each layer calling only the one below; it enables testing with mocked repositories, but "performance" shortcuts that skip the business layer erode it fast.
- A modular monolith (clear module interfaces, no reaching into other modules' tables) is the recommended default; move away only when deployment coupling actually blocks shipping, one component has scaling needs the monolith can't meet, or ownership requires independent deploys.
- Microservices follow DDD bounded contexts with a database per service; costs are network failures, latency chains, sagas instead of transactions and heavy ops. Five engineers on twelve services get the problems without the benefits.
- Event-driven: the producer publishes one event (e.g. OrderPlaced on Kafka/EventBridge/SNS) and returns; consumers react independently and new ones can replay history. Costs: eventual consistency, harder debugging, schema versioning.
- CQRS: normalized transactional write model (e.g. Postgres) plus denormalized read models (document store, search index) updated by projections from events; only worth it when read and write patterns truly diverge, and the lag (ms to seconds) must be acceptable.
- Hexagonal (ports and adapters) targets business logic that can't be tested or changed without its infrastructure.

## Worth learning next

- Enforcing module boundaries in a Node.js modular monolith (lint rules, package boundaries).
- Implementing CQRS projections from Kafka events with idempotent consumers.
