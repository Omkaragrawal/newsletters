---
title: "Day 86: Add GraphQL Support for Flexible Queries"
source: "sdcourse (System Design Course with Java)"
date: 2026-11-24
topic: backend-apis
tags: [graphql, rest, n-plus-one, dataloader, websockets, kafka]
link: "https://sdcourse.substack.com/p/day-86-add-graphql-support-for-flexible"
gmail_thread: "1a20cb1a346a1059"
---

## Summary

A course lesson that adds a GraphQL layer next to an existing REST API for a log platform, to serve clients that need nested data (events plus service metadata plus recent incidents) in one call. The free part focuses on the design decisions: batching to avoid N+1, protecting the endpoint against expensive queries, scaling subscriptions backed by Kafka, and when not to federate.

## Key takeaways

- Keep REST and add GraphQL where clients need different shapes of the same data; the alternative of growing `?include=` parameters becomes unmaintainable.
- A GraphQL resolver graph is effectively a query plan: resolving a field per parent row turns 100 events into 101 DB round trips. DataLoader batches IDs from one execution tick into a single `WHERE id IN (...)`, at the cost of a small wait and only within one request (cache across requests with Redis).
- Open GraphQL endpoints are a DoS vector: enforce depth limits (e.g. max 6) and query cost budgets, as GitHub (node limits) and Shopify (cost per API key) do; consider persisted queries.
- Subscriptions are stateful: do not create one Kafka consumer per WebSocket client. Use one shared consumer per gateway instance feeding a multicast sink, and filter per subscriber after fan-out.
- Stay with a single schema while there is one team and one datastore; federation adds a gateway hop and subgraph-unavailability failures you do not need yet.

## Links

- [Day 86: Add GraphQL Support for Flexible Queries](https://sdcourse.substack.com/p/day-86-add-graphql-support-for-flexible) — The lesson itself, which has no outbound links; the free preview covers DataLoader batching, query depth and cost limits, Kafka-backed subscriptions and schema stitching versus one schema, and the build is for paid subscribers.

## Packages and tools

- [GraphQL](https://graphql.org) — Query language added beside the existing REST API · area: web-frameworks
- [Spring for GraphQL](https://spring.io/projects/spring-graphql) — Spring Boot starter that hosts the schema, resolvers and BatchLoaderRegistry · area: web-frameworks
- [java-dataloader](https://github.com/graphql-java/java-dataloader) — Batches per-parent lookups from one execution tick into one IN query · area: web-frameworks
- [Project Reactor](https://projectreactor.io) — Reactive library whose multicast sink fans one Kafka consumer out to many subscriptions · area: utilities
- [Apache Kafka](https://kafka.apache.org) — Event source for GraphQL subscriptions · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org) — Primary datastore behind the resolvers · area: databases-orms
- [Redis](https://redis.io) — Cross-request cache, since DataLoader only caches within one request · area: databases-orms
- [Apollo Federation](https://www.apollographql.com/docs/federation/) — Multi-team schema composition the lesson says to avoid until it is needed · area: web-frameworks

## Worth learning next

- DataLoader and query cost analysis in Node.js GraphQL servers (Apollo, Mercurius).
- Fanning out one Kafka consumer to many WebSocket clients in Node.js.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-86-add-graphql-support-for-flexible
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20cb1a346a1059)
