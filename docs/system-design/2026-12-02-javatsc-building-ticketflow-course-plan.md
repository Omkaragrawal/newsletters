---
title: "Hands-On Distributed Systems: Building TicketFlow"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-12-02
topic: system-design
tags: [distributed-systems, spring-boot, reservations, idempotency, saga, learning]
link: "https://javatsc.substack.com/p/hands-on-distributed-systems-building"
gmail_thread: "1a2358bacb37976c"
---

## Summary

The introduction to a 60-lesson course that grows one system, TicketFlow (concert ticket sales), from a single process to an event-driven, observable set of services. The domain is chosen so that failures show up plainly: double-sold seats, charges with no ticket, bookings that exist in one service and not another. Every lesson ends with something to run (a failing-then-passing test, a throughput dashboard, a request trace), and each module ends by proving a claim under load. It is mostly a curriculum map, useful as a study plan for distributed-systems topics.

## Key takeaways

- Learn distributed systems through interactions, not parts: the hard failures come from components meeting under load, which diagrams don't predict.
- Measure, don't assume: Day 1 models 10,000 buyers for 500 seats and asks you to find where one server stops keeping up; Lesson 12 fixes double-booking with row-level locks and records the throughput cost.
- Module order is a reasonable study path: stateless load-balanced service on PostgreSQL → locking, isolation levels, idempotency keys, rate limiting → service split with circuit breakers, retries, bulkheads → Kafka events, outbox, sagas, DLQs → CAP, replication lag, partitioning, caching, CQRS, event sourcing → tracing, metrics, SLOs, chaos and load tests.
- Module checkpoints are concrete claims to prove: zero double-bookings at 10,000 buyers, a saga that completes after a broker failure, a read path that stays steady under heavy writes.
- Keep one codebase across lessons so each fix lands in code you already trust, which mirrors real work better than fresh tutorial projects.
- Stack: Java 25 and Spring Boot 4; Wednesday lessons are free, Friday lessons paid.

## Links

- [Hands-On Distributed Systems: Building TicketFlow](https://javatsc.substack.com/p/hands-on-distributed-systems-building) — The course introduction itself: method, pain points it targets, the six-module curriculum and format.

## Packages and tools

- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework used for TicketFlow (version 4) · area: web-frameworks
- [PostgreSQL](https://www.postgresql.org/) — Relational database backing the booking service · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Event broker used from Module 4 for events, outbox and sagas · area: messaging-queues
- [Docker](https://www.docker.com/) — Optional container path for running each lesson · area: devops-infra

## Worth learning next

- Pessimistic vs optimistic locking for seat holds, and how to measure the throughput cost.
- Transactional outbox and saga orchestration with Kafka (applies directly to Node.js services).

## Source

- Issue on the web: https://javatsc.substack.com/p/hands-on-distributed-systems-building
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2358bacb37976c)
