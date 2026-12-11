---
title: "Deloitte USI Java Full-Stack Interview Experience"
source: "Pragmatic Engineers"
date: 2026-10-20
topic: backend-apis
tags: [interview-prep, jvm, kafka, microservices, n-plus-one, resilience]
link: "https://pragmaticengineers.substack.com/p/deloitte-usi-java-full-stack-interview"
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

## Worth learning next

- Kafka consumer offset commits, retries and dead-letter topics in a Node.js consumer (KafkaJS)
- Saga pattern with compensating actions and idempotent handlers for an order workflow
