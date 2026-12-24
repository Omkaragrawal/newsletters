---
title: "GraphQL Weekly - Issue 402"
source: "GraphQL Weekly"
date: 2026-01-31
topic: backend-apis
tags: [graphql, api-design, caching, federation]
link: ""
gmail_thread: "19c156dc0031067f"
---

## Summary

A short digest (dated Jan 29, 2026). The useful items are Apollo's new router-native response cache for GraphOS Router, which replaces its older entity caching, and a WunderGraph guide with ten principles for GraphQL schema design. It also flags a podcast with Luca Maraschi and Matteo Collina on GraphQL in large companies, GraphQLConf 2026 (May 6-7, Menlo Park), and two social threads on GraphQL's quieter, post-hype phase.

## Key takeaways

- Apollo moved caching into the router itself: GraphQL-aware response caching that cuts load on subgraphs and end-to-end latency, as a full rewrite of the earlier entity caching.
- Schema design advice to apply: design around client capabilities rather than database tables, model errors and nullability on purpose, standardise pagination and plan for federation early.
- The enterprise podcast's point: a backend-for-frontend layer does not fully remove overfetching; multi-service data flows still need normalised caching and observability.
- GraphQL has left the hype cycle; it is now steady infrastructure while developer attention has moved to AI.

## Links

### Announcements

- [Introducing Response Caching: GraphQL-aware performance for your graph](https://www.apollographql.com/blog/introducing-response-caching) — Apollo's announcement of a router-native response cache in GraphOS Router that replaces entity caching. (not read: fetch limit)

### Articles

- [10 Principles for Designing Good GraphQL Schemas](https://wundergraph.com/blog/graphql-schema-design-principles) — WunderGraph's ten schema principles: capability-based design, error handling, nullability, pagination and federation, with pitfalls drawn from eBay and SoundCloud. (not read: fetch limit)

## Packages and tools

- [Apollo GraphOS Router](https://github.com/apollographql/router) — Federation router; now ships a GraphQL-aware response cache that replaces entity caching. · area: web-frameworks
- [Relay](https://github.com/facebook/relay) — Meta's GraphQL client framework, mentioned in a thread about a new language for GraphQL+Relay CRUD apps. · area: frontend-ui

## Worth learning next

- Caching GraphQL responses safely: per-field cache hints, private versus public data, and invalidation in a federated graph.
- Cursor-based pagination and error unions in a Node.js GraphQL server (Apollo Server, GraphQL Yoga or Mercurius).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c156dc0031067f)
