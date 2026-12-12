---
title: "Deloitte USI Java Full-Stack Interview Experience"
source: "Pragmatic Engineers"
date: 2026-10-20
topic: backend-apis
tags: [interview-prep, jvm, kafka, microservices, n-plus-one, resilience]
link: "https://pragmaticengineers.substack.com/p/deloitte-usi-java-full-stack-interview"
gmail_thread: "1a157beaa04dcbe8"
---

## Summary

A shared interview experience for a Java full-stack role, with the questions grouped into six areas: core Java and concurrency, Spring Boot and Hibernate, microservices and resilience, Kafka, SQL, and coding problems. Each area comes with a preparation tip that pushes beyond definitions to internals, trade-offs and production failure scenarios. Worked examples include a self-join to find employees earning more than their managers, a Java Streams sort-and-partition problem, and the stack-based balanced-brackets check. The post notes that this is one candidate's experience, not an official question list.

## Key takeaways

- Core Java questions focus on internals: HashMap buckets, collisions and resizing; fail-fast vs fail-safe iterators; generics wildcards; ReentrantLock vs ReentrantReadWriteLock; Future vs CompletableFuture.
- Hibernate: know first- vs second-level cache and how to find and fix N+1 queries (fetch joins, entity graphs, batch fetching, eager vs lazy trade-offs).
- Microservices: saga orchestration vs choreography, securing service-to-service calls, circuit breaker, retry and bulkhead, and exponential backoff with jitter; explain them with an order, inventory, payment and shipping flow.
- Kafka: topics, partitions, consumer groups and offsets; when to send to a dead-letter queue; producer acks and replication. Think through consumer crashes, poison messages and producer retries after an uncertain response.
- SQL: composite indexes, stored procedures vs triggers, and reading an execution plan for a slow query.
- For every topic ask: how does it work internally, when would I use it, and what trade-offs or failure modes come with it?

## Links

- [Deloitte USI Java Full-Stack Interview Experience](https://pragmaticengineers.substack.com/p/deloitte-usi-java-full-stack-interview) — The post itself has no outbound content links; it collects one candidate's interview questions on core Java, Spring Boot and Hibernate, microservices resilience, Kafka, SQL and coding problems, each with a tip to prepare internals and failure modes rather than definitions.

## Packages and tools

- [Java](https://dev.java/) — The language at the centre of the interview, with questions on HashMap internals, iterators, generics, locks, CompletableFuture and Streams. · area: runtime
- [Spring Boot](https://spring.io/projects/spring-boot) — Opinionated framework for building Spring services; questions cover auto-configuration, filters and request handling. · area: web-frameworks
- [Spring MVC](https://docs.spring.io/spring-framework/reference/web/webmvc.html) — Spring's servlet-based web framework, asked about alongside filters and interceptors. · area: web-frameworks
- [Hibernate](https://hibernate.org/orm/) — Java ORM; the post focuses on first- and second-level caches and fixing N+1 queries. · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Distributed event log; questions on partitions, consumer groups, offsets, acks and dead-letter handling. · area: messaging-queues

## Worth learning next

- Kafka consumer offset commits, retries and dead-letter topics in a Node.js consumer (KafkaJS)
- Saga pattern with compensating actions and idempotent handlers for an order workflow

## Source

- Issue on the web: https://pragmaticengineers.substack.com/p/deloitte-usi-java-full-stack-interview
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a157beaa04dcbe8)
