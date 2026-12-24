---
title: "GraphQL Weekly - Issue 421"
source: "GraphQL Weekly"
date: 2026-08-13
topic: backend-apis
tags: [graphql, graphql-federation, websockets, persisted-queries, digest]
link: ""
gmail_thread: "19ffbe91f09fe26e"
---

## Summary

A short, tools-heavy GraphQL issue dated 13 August 2026. The Guild shipped three Hive updates: SCIM 2.0 user and group provisioning in Hive Console, pooled WebSocket connections for subscriptions in Hive Router, and IAM authentication for self-hosted Hive Console (a community contribution). A post introduces buildgql, which derives response types from each operation rather than the schema. The videos cover local federation development with ChilliCream Fusion 16.6 and Aspire, an interview with the GraphQL Code Generator maintainer, and an explainer separating persisted queries, APQ, safelisting and trusted documents. A sponsor banner is left out.

## Key takeaways

- Hive Router now multiplexes subscriptions to the same subgraph over one pooled WebSocket instead of one connection per subscription (10 subscriptions used to mean 10 sockets); `reuse_connections` is on by default, and `traffic_shaping.websocket.execute_mode` (`http` default, `reuse_existing` or `websocket`, overridable per subgraph) decides whether queries and mutations use the pool.
- Hive Console's SCIM 2.0 support (for OIDC orgs, e.g. Okta or Microsoft Entra ID) creates, updates, disables and re-enables users and syncs group memberships with group-to-role mappings; setup needs an org access token with the "Provision users and groups" permission.
- Persisted queries, APQ, safelisting and trusted documents are related but different: only a pre-registered allow list of operations (trusted documents/safelisting) gives the security benefit, while APQ mainly saves bandwidth.
- buildgql's premise: because every query selects a subset of the schema, the response type belongs to the operation, so types should be inferred per operation rather than hand-written.
- GraphQL Code Generator's latest major version brings large efficiency gains, and the interview compares generated types with inference tools like gql.tada.

## Links

All links in this issue go through Mailchimp tracking redirects; items without a clean URL are listed by title.

### Tools and open source

- [Automate User and Group Provisioning with SCIM](https://the-guild.dev/graphql/hive/product-updates/2026-08-11-scim-provisioning) — Hive Console adds SCIM 2.0 for organisations on OIDC: automated user lifecycle (create, update, disable, re-enable), group membership sync and role mappings, configured with an access token and the identity provider's SCIM endpoint.
- [WebSocket Connection Multiplexing in Hive Router](https://the-guild.dev/graphql/hive/product-updates/2026-08-12-hive-router-websocket-multiplexing) — Subscriptions to one subgraph now share a pooled WebSocket, with `reuse_connections` to turn it off and `execute_mode` to route queries and mutations over the pool; each operation stream stays independent.
- IAM authentication for self-hosted Hive Console — A community-contributed feature, praised by The Guild for being scoped in an issue first and split into small, reviewable PRs. (not read: failed)
- buildgql: Type-Safe GraphQL Without Writing a Single Response Type — Argues that response types should come from each operation, not the schema. (not read: failed)

### Videos

- GraphQL Federation Development Just Got Easier (ChilliCream) — Fusion 16.6 and Aspire make local development across several subgraphs simpler. (not read: failed)
- Eddy Nguyen on GraphQL Code Generator — The maintainer on the efficiency gains in the latest major and how generated types sit beside gql.tada. (not read: failed)
- Explained: Persisted Queries, APQs, Safelisting, Trusted Documents (Jeff Auriemma) — Untangles the terms and their effect on performance, observability and security. (not read: failed)

## Packages and tools

- [Hive Router](https://the-guild.dev/graphql/hive/docs/router) — The Guild's Rust GraphQL federation router; now pools subgraph WebSocket connections. · area: http-networking
- [Hive Console](https://the-guild.dev/graphql/hive) — GraphQL schema registry and observability platform; adds SCIM provisioning and IAM auth for self-hosting. · area: devops-infra
- [@graphql-codegen/cli](https://www.npmjs.com/package/@graphql-codegen/cli) — GraphQL Code Generator, generates TypeScript types and hooks from schemas and operations. · area: build-tooling
- [gql.tada](https://www.npmjs.com/package/gql.tada) — Infers GraphQL result and variable types in TypeScript without a codegen step. · area: data-validation
- [Fusion (ChilliCream)](https://chillicream.com/docs/fusion) — ChilliCream's GraphQL federation gateway; 16.6 eases local development. · area: http-networking

## Worth learning next

- Trusted documents (operation allow lists) for a public GraphQL API, and how they cut attack surface.
- Subscription scaling: connection pooling and fan-out between a gateway and subgraphs.
- SCIM provisioning basics, useful whenever an internal tool must follow the company's identity provider.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ffbe91f09fe26e)
