---
title: "GraphQL Weekly - Issue 417"
source: "GraphQL Weekly"
date: 2026-06-19
topic: backend-apis
tags: [graphql, graphql-federation, api-gateway, openapi, rest]
link: ""
gmail_thread: "19ee10bc3a01cdcd"
---

## Summary

A short GraphQL issue. GraphQL.js v17 is now generally available, The Guild's Hive Router added cost-based demand control that enforces per-operation and per-subgraph budgets before a query runs, and ChilliCream released an OpenAPI adapter for Hot Chocolate and Fusion that exposes GraphQL operations as REST endpoints with shared auth, telemetry and Swagger docs. The GraphQL Foundation announced its H1 2026 community grants and a new ambassador cohort. The Apollo Summit announcement and a sponsor banner are left out.

## Key takeaways

- Demand control rejects expensive GraphQL operations by estimated cost before execution, with budgets per operation and per subgraph, which protects a federated graph from deep or wide queries without hand-written depth limits.
- An OpenAPI adapter lets one GraphQL schema also serve REST clients (with the same auth and telemetry), avoiding a second hand-maintained REST API.
- GraphQL.js v17 has moved from beta to a full release, so Node.js GraphQL servers can start planning the upgrade.

## Links

### Tools and open source

- [Introducing GraphQL.js v17](https://graphql.org/blog/2026-06-15-introducing-graphql-js-v17/) — The maintainers announce the v17 release of the reference JavaScript implementation. (not read: fetch limit)
- [Demand Control in Hive Router](https://the-guild.dev/graphql/hive/product-updates/2026-06-15-hive-router-demand-control) — Cost-based protection for federated graphs with per-operation and per-subgraph budgets checked before execution. (not read: fetch limit)
- [Open Your GraphQL API for the REST](https://chillicream.com/blog/2026/06/11/open-your-graphql-api-for-the-rest/) — ChilliCream's OpenAPI adapter turns GraphQL operations into REST endpoints with shared auth, telemetry and Swagger docs. (not read: fetch limit)

### GraphQL Foundation

- Announcing the H1 2026 Grants — Recipients of the foundation's community grants for work that advances the ecosystem. (not read: failed)
- Meet the latest 2026 Ambassador Cohort — New GraphQL ambassadors, from library maintainers to meetup organisers and educators. (not read: failed)

## Packages and tools

- [graphql](https://www.npmjs.com/package/graphql) — GraphQL.js reference implementation; v17 released. · area: web-frameworks
- [Hive Router](https://the-guild.dev/graphql/hive/docs/router) — Rust GraphQL federation router; adds cost-based demand control. · area: http-networking
- [HotChocolate.Fusion.Adapters.OpenApi](https://www.nuget.org/packages/HotChocolate.Fusion.Adapters.OpenApi) — .NET adapter exposing GraphQL operations as OpenAPI/REST endpoints. · area: web-frameworks

## Worth learning next

- Query cost analysis for GraphQL in Node.js (graphql-query-complexity style budgets) vs router-level demand control.
- Serving REST and GraphQL from one schema, and the trade-offs for caching and versioning.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ee10bc3a01cdcd)
