---
title: "Federated GraphQL: The Distributed Schema That's Rewriting Microservices"
source: "The Backend Developers"
date: 2026-09-25
topic: backend-apis
tags: [graphql, microservices, api-gateway, schema-evolution]
link: "https://thebackenddevelopers.substack.com/p/federated-graphql-the-distributed"
gmail_thread: "1a0d769b08ea37a5"
---

## Summary

An argument for GraphQL federation as the recomposition layer for microservices, in place of a central API gateway that owns data shaping and becomes a ticket queue. Each team owns a subgraph; a composition step merges them into one supergraph using directives, and a router fans queries out and stitches results. It shows a two-service example in Python's Strawberry (products owns `Product`, stock extends it with `stockLevel`) queried from Apollo Client, then covers governance, tool options and production pitfalls.

## Key takeaways

- Federation is a type-system solution: `@key` declares an entity's shared identity, `@external` marks fields owned elsewhere, `@shareable` allows several resolvers, `@requires`/`@provides` describe cross-subgraph dependencies; the router just executes the plan.
- Composition validates the whole supergraph before deploy, so schema drift fails on a pull request instead of in production; wire a schema registry check into CI.
- Govern ownership: extend another team's entity only when you genuinely contribute fields, or types like `User` grow to hundreds of fields.
- The router becomes critical infrastructure: fan-out to many subgraphs needs batching and caching to avoid N+1 latency.
- Authorization gets harder because any subgraph can add fields to any entity; classify data per field.
- Options: Apollo Federation (default, rover CLI, Apollo Router), Netflix DGS (JVM), Hive (open-source registry and gateway), Hasura remote joins, GraphQL Mesh (REST/gRPC/SOAP sources), WunderGraph (server-defined operations).

## Links

- [Federated GraphQL: The Distributed Schema That's Rewriting Microservices](https://thebackenddevelopers.substack.com/p/federated-graphql-the-distributed) — The post itself; its 15 references (Apollo federated schema design, Strawberry/GraphOS, WunderGraph guide, microservice pattern articles) were tracking redirects that could not be resolved.

## Packages and tools

- [@apollo/client](https://www.npmjs.com/package/@apollo/client) — GraphQL client used to query the federated router. · area: http-networking
- [Strawberry](https://strawberry.rocks/) — Python GraphQL library with built-in federation support. · area: web-frameworks
- [Apollo Federation](https://www.apollographql.com/docs/federation/) — Federation spec, rover CLI and Apollo Router for composing and serving supergraphs. · area: web-frameworks
- [GraphQL Mesh](https://the-guild.dev/graphql/mesh) — Builds one GraphQL schema over REST, gRPC, SOAP or databases. · area: web-frameworks

## Worth learning next

- Building a Node.js subgraph with `@apollo/subgraph` and composing it locally with rover.
- DataLoader-style batching to keep federated entity resolution off the N+1 path.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/federated-graphql-the-distributed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d769b08ea37a5)
