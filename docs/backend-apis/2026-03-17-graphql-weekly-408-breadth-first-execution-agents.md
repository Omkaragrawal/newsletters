---
title: "GraphQL Weekly - Issue 408"
source: "GraphQL Weekly"
date: 2026-03-17
topic: backend-apis
tags: [graphql, performance, mcp, ai-agents, caching]
link: "https://www.graphqlweekly.com/issues/408"
gmail_thread: "19cfcf61464bcccc"
---

## Summary

Issue 408 covers Shopify's breadth-first GraphQL executor, Hive's App Deployments reaching general availability and a native Rust plugin system for Hive Router, Apollo's rebuilt Kotlin normalized cache, and two items on exposing APIs to AI agents: Apollo's MCP Server turning a schema into an agent tool catalog and Rhys Sullivan's "Executor" backend for agents. The email body was empty, so the note is built from the issue's web page.

## Key takeaways

- Shopify found its slowest GraphQL queries were bound by the resolver loop, not the database; its breadth-first executor (Cardinal) resolves a field across all list items at once and reports about 15x faster execution, 6x less GC pressure and 4 seconds off P50 on large lists.
- Hive App Deployments keep an app version's GraphQL operations working across schema changes by combining persisted documents, per-version observability and breaking-change checks conditioned on which operations are still in use.
- A GraphQL schema can double as an agent tool catalog: Apollo's MCP Server exposes operations as discoverable tools, deployable on AWS Lambda, Vercel or Cloudflare.
- Apollo Kotlin's new normalized cache adds Relay-style pagination, type- and field-level TTLs, partial cache results and garbage collection.

## Links

- [Hive App Deployments are generally available](https://the-guild.dev/graphql/hive/product-updates/2026-03-05-app-deployments) — App Deployments leave testing: persisted documents per app version, per-version observability and conditional breaking-change detection. (not read: fetch limit)
- [The new Apollo Kotlin normalized cache](https://www.apollographql.com/blog/the-new-apollo-kotlin-normalized-cache) — A from-scratch rewrite adding Relay-style pagination, TTL expiry, partial results and built-in garbage collection. (not read: fetch limit)
- [Hive Router plugin system](https://the-guild.dev/graphql/hive/product-updates/2026-03-05-hive-router-plugin-system) — Hive Router v0.0.40 lets developers implement a Rust `RouterPlugin` trait to hook into the whole request lifecycle. (not read: fetch limit)
- [Rhys Sullivan's Executor](https://x.com/RhysSullivan/status/2030885614502183367) — A backend-for-frontend aimed at AI agents: a TypeScript runtime, a discoverable tool catalog and one place to connect MCP servers, OpenAPI and GraphQL APIs. (not read: failed)
- [How to build AI agents using your GraphQL schema](https://www.apollographql.com/blog/how-to-build-ai-agents-using-your-graphql-schema) — Uses Apollo MCP Server to turn a schema into agent-callable tools and covers production deployment on Lambda, Vercel and Cloudflare. (not read: fetch limit)
- [Shopify’s journey to faster breadth-first GraphQL execution](https://shopify.engineering/faster-breadth-first-graphql-execution) — Why resolver overhead dominated Shopify's slowest queries and how the breadth-first Cardinal executor cut execution time and GC pressure. (not read: fetch limit)

## Packages and tools

- [Hive Router](https://github.com/graphql-hive/router) — The Guild's Rust GraphQL federation router, now with native plugins · area: http-networking
- [Apollo MCP Server](https://github.com/apollographql/apollo-mcp-server) — Exposes GraphQL operations as MCP tools for AI agents · area: ai-llm
- [Apollo Kotlin](https://github.com/apollographql/apollo-kotlin) — GraphQL client for Kotlin/Android with a new normalized cache · area: http-networking

## Worth learning next

- Why depth-first resolver execution is slow for large lists and how DataLoader-style batching compares with breadth-first execution in Node.js GraphQL servers.
- Persisted operations and usage-based breaking-change checks for API evolution.

## Source

- Issue on the web: https://www.graphqlweekly.com/issues/408
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfcf61464bcccc)
