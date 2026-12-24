---
title: "GraphQL Weekly - Issue 411"
source: "GraphQL Weekly"
date: 2026-04-09
topic: backend-apis
tags: [graphql, api-gateway, event-sourcing, postgresql]
link: "https://www.graphqlweekly.com/issues/411"
gmail_thread: "19d7367c4d61d7d0"
---

## Summary

A short issue: Trivago on using a GraphQL gateway to unify internal APIs rather than to serve customer apps, a talk on pairing event sourcing with GraphQL, and FraiseQL, a database-first framework that serves one schema over several protocols without resolvers. The email body was empty, so the note is built from the issue's web page.

## Key takeaways

- A GraphQL gateway is also useful inside the company: one typed graph over many internal services gives internal consumers a single, discoverable API, not just a backend-for-frontend for web and mobile.
- Event sourcing fits complex domains behind GraphQL: an append-only event log is claimed to speed development, ease long-term evolution, and give AI-assisted development a clear record to work from.
- Database-first APIs (FraiseQL): writes go to tables, reads come from views, business logic lives in SQL functions, so each request runs a single query with no resolvers or ORM and no N+1 problem.

## Links

- [Unifying Internal APIs: A Different Use Case for GraphQL Gateways (Trivago)](https://www.linkedin.com/posts/trivagonv_we-had-a-problem-many-companies-face-too-activity-7445473901792509952-mJdR/) — Trivago's account of putting internal APIs behind a GraphQL gateway. (not read: failed)
- [Event Sourcing + GraphQL = ♥️ (Mike Astle, Xolvio)](https://www.youtube.com/watch?v=1p2OAsYdUV0) — Talk arguing event sourcing makes complex systems faster to build and evolve, including with AI help. (not read: failed)
- [FraiseQL](https://fraiseql.dev) — Schema defined in Python, TypeScript or Go and served as GraphQL, REST, gRPC or Arrow Flight from one Rust binary, using views and SQL functions against PostgreSQL, MySQL, SQLite or SQL Server.

## Packages and tools

- [FraiseQL](https://fraiseql.dev) — Compiled, database-first API framework (Rust binary; views and SQL functions instead of resolvers) · area: web-frameworks

## Worth learning next

- Compare a federated GraphQL gateway over internal Node.js services with a REST API gateway: schema ownership, auth and caching.
- Event sourcing with read models (CQRS) exposed through GraphQL queries and subscriptions.

## Source

- Issue on the web: https://www.graphqlweekly.com/issues/411
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d7367c4d61d7d0)
