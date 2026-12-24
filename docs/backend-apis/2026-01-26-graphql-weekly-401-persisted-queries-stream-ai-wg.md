---
title: "GraphQL Weekly - Issue 401"
source: "GraphQL Weekly"
date: 2026-01-26
topic: backend-apis
tags: [graphql, api-design, api-security, ai-agents]
link: ""
gmail_thread: "19bfbae9e7310f12"
---

## Summary

A short digest dated Jan 25, 2026. The technical items are an argument that persisted queries give GraphQL REST's strengths, a video on how attackers mine GraphQL introspection and responses for bugs, the GraphQL AI Working Group's January recap (semantic introspection, a `@mock` directive, small-hardware schema embeddings), Apollo Client 4.1 adding `@stream`, and a WPGraphQL release. It also opens the GraphQLConf 2026 call for proposals and asks for volunteer talk reviewers. A sponsor banner is left out.

## Key takeaways

- Persisted queries let GraphQL behave like REST where it matters: fixed, pre-registered operations can be sent as GET requests that CDNs cache, are predictable to operate and work with standard HTTP tooling, while clients keep per-field selection; what is missing is a standard protocol for them.
- Introspection is an attack map: exposed schema metadata reveals hidden operations, sensitive fields and authorisation gaps, so disable or restrict introspection in production and check authorisation per field, not just per endpoint.
- GraphQL is being shaped for agents: a Semantic Introspection RFC adds machine-readable intent and relationship metadata, and a prototype shows type- and field-level schema embeddings for navigation running on about 8 GB of RAM.
- Apollo Client 4.1 supports `@stream`, so large lists render incrementally instead of waiting for the whole response.

## Links

### Community and events

- [GraphQLConf 2026 call for proposals](https://sessionize.com/graphqlconf-2026/) — Talk submissions for GraphQLConf 2026, then planned for May 6-7 at Meta's Menlo Park campus. (not read: fetch limit)
- [Seeking GraphQL subject matter experts](https://graphql.org/blog/2026-01-16-seeking-graphql-subject-matter-experts/) — The GraphQL Foundation wants experienced practitioners and maintainers to review and rate GraphQLConf talks during February 12-18; applications were extended to February 1.

### Articles and videos

- GraphQL loves REST: the best of both worlds — Martin Bonnin argues persisted queries give GraphQL CDN caching, predictability and normal HTTP tooling while keeping per-field lifecycle control, and calls for a standard protocol; the clean article URL could not be found. (not read: failed)
- How Hackers Analyze GraphQL Responses for High-Impact Bugs — A video on using introspection and response analysis to find hidden operations, sensitive fields and authorisation flaws, aimed at bug bounty hunters and pentesters; the clean URL could not be found. (not read: failed)

### GraphQL Foundation working groups

- [GraphQL AI Working Group Recap: January 2026](https://graphql.org/blog/2026-01-22-recap-jan-2026-ai-wg) — The group reviewed a Semantic Introspection RFC adding intent and relationship metadata, a proposed `@mock` directive so client tooling can return predefined JSON without a live backend, and an Ollama-based prototype generating schema embeddings on modest hardware (as little as 8 GB RAM).

### Releases

- [WPGraphQL](https://wordpress.org/plugins/wp-graphql/) — v2.7.0 of the WordPress GraphQL plugin adds siteIcon and siteIconUrl fields, more settings sanitisation, graphql-php 15.29.4 and GraphiQL improvements. (not read: fetch limit)
- [Stream all the things with Apollo Client 4.1](https://www.apollographql.com/blog/announcement/stream-all-the-things-with-apollo-client-4-1) — Apollo Client 4.1 adds support for the `@stream` directive so long lists arrive and render incrementally. (not read: fetch limit)

## Packages and tools

- [@apollo/client](https://www.npmjs.com/package/@apollo/client) — GraphQL client for JavaScript; 4.1 adds `@stream` support for incremental list delivery. · area: http-networking
- [WPGraphQL](https://github.com/wp-graphql/wp-graphql) — GraphQL API plugin for WordPress; 2.7.0 adds site icon fields and bumps graphql-php. · area: web-frameworks
- [Ollama](https://github.com/ollama/ollama) — Local model runner used in the AI WG's schema-embedding prototype. · area: ai-llm

## Worth learning next

- Set up persisted queries (an operation allow-list sent over GET) on a Node.js GraphQL server and put a CDN in front to see the cache hit rate.
- Audit a GraphQL API for production introspection and field-level authorisation gaps.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bfbae9e7310f12)
