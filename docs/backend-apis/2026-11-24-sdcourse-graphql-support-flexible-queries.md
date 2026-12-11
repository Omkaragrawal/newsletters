---
title: "Day 86: Add GraphQL Support for Flexible Queries"
source: "sdcourse (System Design Course with Java)"
date: 2026-11-24
topic: backend-apis
tags: [graphql, rest, n-plus-one, dataloader, websockets, kafka]
link: "https://sdcourse.substack.com/p/day-86-add-graphql-support-for-flexible"
---

## Summary

A course lesson that adds a GraphQL layer next to an existing REST API for a log platform, to serve clients that need nested data (events plus service metadata plus recent incidents) in one call. The free part focuses on the design decisions: batching to avoid N+1, protecting the endpoint against expensive queries, scaling subscriptions backed by Kafka, and when not to federate.

## Key takeaways

- Keep REST and add GraphQL where clients need different shapes of the same data; the alternative of growing `?include=` parameters becomes unmaintainable.
- A GraphQL resolver graph is effectively a query plan: resolving a field per parent row turns 100 events into 101 DB round trips. DataLoader batches IDs from one execution tick into a single `WHERE id IN (...)`, at the cost of a small wait and only within one request (cache across requests with Redis).
- Open GraphQL endpoints are a DoS vector: enforce depth limits (e.g. max 6) and query cost budgets, as GitHub (node limits) and Shopify (cost per API key) do; consider persisted queries.
- Subscriptions are stateful: do not create one Kafka consumer per WebSocket client. Use one shared consumer per gateway instance feeding a multicast sink, and filter per subscriber after fan-out.
- Stay with a single schema while there is one team and one datastore; federation adds a gateway hop and subgraph-unavailability failures you do not need yet.

## Worth learning next

- DataLoader and query cost analysis in Node.js GraphQL servers (Apollo, Mercurius).
- Fanning out one Kafka consumer to many WebSocket clients in Node.js.
