---
title: "10 Software Architecture Patterns and When to Use Each"
source: "System Design Nuggets"
date: 2026-10-13
topic: architecture
tags: [architecture-patterns, microservices, modular-monolith, cqrs, event-driven, layered-architecture]
link: "https://designgurus.substack.com/p/10-software-architecture-patterns"
gmail_thread: "1a131c4bb58fa9ef"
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

## Links

- [10 Software Architecture Patterns and When to Use Each](https://designgurus.substack.com/p/10-software-architecture-patterns) — The post has no outbound content links; the free part explains layered, monolithic (modular monolith), microservices, event-driven and CQRS patterns by the problem each solves, its mechanism and its cost, and stops at the start of hexagonal architecture.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database used as the normalised, transactional write model in the CQRS example · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — AWS key-value and document database, given as the store you could swap in by rewriting only the data access layer · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Durable event log named as an event bus, valued for letting new consumers replay history · area: messaging-queues
- [Amazon EventBridge](https://aws.amazon.com/eventbridge/) — AWS serverless event bus listed as an event-driven backbone option · area: messaging-queues
- [Amazon SNS](https://aws.amazon.com/sns/) — AWS pub/sub notification service listed as another event bus option · area: messaging-queues
- [MongoDB](https://www.mongodb.com/) — Document database used for the denormalised per-user order history read model · area: databases-orms
- [Elasticsearch](https://www.elastic.co/elasticsearch) — Search engine used as a second read model so orders can be searched by status · area: databases-orms
- [gRPC](https://grpc.io/) — RPC framework named with REST for synchronous calls between microservices · area: http-networking

## Worth learning next

- Enforcing module boundaries in a Node.js modular monolith (lint rules, package boundaries).
- Implementing CQRS projections from Kafka events with idempotent consumers.

## Source

- Issue on the web: https://designgurus.substack.com/p/10-software-architecture-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a131c4bb58fa9ef)
