---
title: "GraphQL Weekly - Issue 422"
source: "GraphQL Weekly"
date: 2026-08-27
topic: backend-apis
tags: [graphql, schema-registry, persisted-queries, performance, digest]
link: ""
gmail_thread: "1a0446473a4176de"
---

## Summary

A short GraphQL issue dated 27 August 2026. Three tool items come from The Guild's Hive: schema checks that understand GitHub merge queues, Apollo persisted query manifests accepted directly by the Hive CLI, and a small "GraphQL Scratchpad" for mocking schemas with Faker.js data. The articles cover Shopify's breadth-first GraphQL executor and calling a GraphQL API from CrowdStrike Falcon Foundry, which only accepts OpenAPI specs. Two videos discuss the new HTTP QUERY method for GraphQL over HTTP and Robert Balicki's Isograph framework. A sponsor banner is left out.

## Key takeaways

- Shopify rewrote GraphQL execution to run breadth-first (resolve one field across all objects at a level, then move down) instead of the usual depth-first, per-object walk; search coverage of the post reports query latency cut by up to 15x, mostly by avoiding the hidden per-object resolver overhead on large lists.
- In a GitHub merge queue the PR's own base is not what lands next, so Hive's schema checks now diff a queue entry against its queue base commit, which isolates the schema change of that one PR instead of flagging changes from PRs ahead of it.
- Teams already producing Apollo persisted query manifests can create Hive app deployments (persisted document sets) from those files directly, with no format conversion step.
- HTTP QUERY is a safe, idempotent method that carries a request body, so GraphQL over HTTP can send large queries cacheably without squeezing them into GET query strings; the GraphQL over HTTP spec plans to support it.
- When a platform only integrates OpenAPI-described APIs (Falcon Foundry here), a GraphQL endpoint can be wrapped by describing the single POST endpoint and its query/variables body in an OpenAPI spec.

## Links

All links in this issue go through Mailchimp tracking redirects; clean URLs were found by search. The fetch budget was used up, so summaries come from the issue text and search results.

### Tools and open source

- [Hive Console: Improved Schema Checks in GitHub Merge Queues](https://the-guild.dev/graphql/hive/product-updates/2026-08-19-github-merge-queue-schema-checks) — Schema checks for a merge queue entry now compare against its base commit, so only the current PR's schema changes are reported. (not read: fetch limit)
- GraphQL Scratchpad — A playground where you define any schema and send operations that get Faker.js-generated responses, for quick experiments. (not read: link not resolved)
- [Apollo Persisted Query Manifests in Hive Console CLI](https://the-guild.dev/graphql/hive/product-updates/2026-08-19-apollo-persisted-query-manifests) — Hive app deployments can be created straight from Apollo persisted query manifest files. (not read: fetch limit)

### Articles

- [Shopify's journey to faster breadth-first GraphQL execution](https://shopify.engineering/faster-breadth-first-graphql-execution) — Shopify questions the hidden costs of conventional depth-first GraphQL execution and describes rewriting it to run breadth-first (the engine, called Cardinal in coverage, was also presented at GraphQLConf 2026). (not read: fetch limit)
- [Working with GraphQL APIs in Falcon Foundry](https://www.crowdstrike.com/tech-hub/ng-siem/working-with-graphql-apis-in-falcon-foundry/) — How to call a GraphQL API from a Falcon Foundry app when its API integrations only accept OpenAPI specs. (not read: fetch limit)

### Videos

- HTTP QUERY coming to GraphQL! (Jeff Auriemma) — Explains the new HTTP QUERY verb and how a coming GraphQL over HTTP spec release will support it. (not read: link not resolved)
- Isograph and GraphQL's missing pieces with Robert Balicki (Jeff Auriemma) — Interview with the former Relay team member and creator of Isograph on its design principles and what GraphQL still lacks. (not read: link not resolved)

## Packages and tools

- [Hive Console](https://the-guild.dev/graphql/hive) — GraphQL schema registry and observability platform; schema checks now understand GitHub merge queues. · area: devops-infra
- [@graphql-hive/cli](https://www.npmjs.com/package/@graphql-hive/cli) — Hive Console CLI; can create app deployments from Apollo persisted query manifests. · area: cli-terminal
- [@faker-js/faker](https://www.npmjs.com/package/@faker-js/faker) — Fake data generator used by GraphQL Scratchpad for mock responses. · area: testing
- [Isograph](https://github.com/isographlabs/isograph) — GraphQL-based framework for building React apps with colocated data requirements. · area: frontend-ui
- [Falcon Foundry](https://developer.crowdstrike.com/foundry/data-capabilities/api-integrations/) — CrowdStrike's low-code app platform whose API integrations take OpenAPI specs. · area: security

## Worth learning next

- How GraphQL executors resolve lists and why per-object resolver calls (and DataLoader batching) dominate latency on large responses.
- Schema checks in CI for a Node.js GraphQL API, including merge-queue behaviour.
- HTTP QUERY semantics and caching, compared with GET and POST for API reads.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0446473a4176de)
