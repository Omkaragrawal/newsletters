---
title: "GraphQL Weekly - Issue 406"
source: "GraphQL Weekly"
date: 2026-03-02
topic: backend-apis
tags: [graphql, mcp, schema-evolution, api-gateway, typescript]
link: "https://www.graphqlweekly.com/issues/406"
gmail_thread: "19cab315a193493b"
---

## Summary

A short issue (dated Mar 1) with six items: a big developer-experience overhaul of GraphQL Codegen's TypeScript operations and client preset (v6), GraphQL Armor passing 212,000 weekly npm downloads, an essay on schema evolution and semantic drift that frames schema registries as "parse, don't validate" at the version boundary, Apollo joining the Agentic AI Foundation, and two tutorials: response streaming with Amazon API Gateway plus GraphQL Yoga's `@stream`, and connecting AI agents to a GraphQL API through MCP with type-safe tool configuration.

## Key takeaways

- A schema registry is "parse, don't validate" applied between versions: check every schema change against what clients actually use before it ships, rather than discovering semantic drift in production.
- GraphQL Codegen v6 (typescript-operations and client-preset) generates less code with stricter types and fewer dependencies; there is an alpha and a migration guide, so plan the upgrade rather than bumping blindly.
- Amazon API Gateway response streaming pairs with GraphQL Yoga's `@stream` directive to send list items incrementally from a serverless backend instead of waiting for the full response.
- Exposing a GraphQL API to agents through MCP works best when each tool maps to a named, typed operation, so the agent can only run vetted queries.
- GraphQL Armor (from Escape and The Guild) is now widely used to add depth, cost, alias and introspection limits to GraphQL servers.

## Links

### Releases

- [GraphQL Codegen DX overhaul](https://x.com/eddeee888/status/2027674385495040272) — Eddy Nguyen announces typescript-operations and client-preset v6 with less generated output, better defaults, stronger types and fewer dependencies, plus an alpha and a migration guide. (not read: failed)

### Tools and open source

- [GraphQL Armor hits 212,000 weekly npm downloads](https://www.linkedin.com/posts/acarossio_graphql-armor-just-hit-212000-weekly-downloads-activity-7433163916127662081-ceXs/) — Escape's CTO on the fast growth of the open-source GraphQL security middleware built with The Guild. (not read: failed)

### Articles

- [What Functional Programmers Get Wrong About Systems](https://www.iankduncan.com/engineering/2026-02-09-what-functional-programmers-get-wrong-about-systems) — A long essay on schema evolution and semantic drift that treats GraphQL schema registries as "parse, don't validate" applied at version boundaries. (not read: fetch limit)

### Announcements

- [Apollo GraphQL joins the Agentic AI Foundation](https://www.apollographql.com/newsroom/press-releases/apollo-graphql-joins-agentic-ai-foundation-to-advance-open-standards-for-agent-to) — Apollo becomes a Silver member alongside Anthropic, Block, OpenAI and others that steward open standards for connecting AI agents to APIs. (not read: fetch limit)

### Tutorials

- [GraphQL Response Streaming with Amazon API Gateway and GraphQL Yoga](https://dev.to/danielbayerlein/graphql-response-streaming-with-amazon-api-gateway-and-graphql-yoga-3f9e) — Daniel Bayerlein combines API Gateway's response streaming with Yoga's `@stream` directive to deliver incremental results. (not read: fetch limit)
- [Connect AI Agents to Your GraphQL API Using MCP and Type-Safe Tool Configuration](https://www.apollographql.com/blog/connect-ai-agents-to-your-graphql-api-using-mcp-and-type-safe-tool-configuration) — Apollo walks through exposing a GraphQL API to agents over Model Context Protocol, with type-safe tool definitions, secure execution and tool patterns. (not read: fetch limit)

## Packages and tools

- [GraphQL Code Generator](https://github.com/dotansimha/graphql-code-generator) — Generates TypeScript types and hooks from GraphQL schemas and operations; v6 of typescript-operations and client-preset trims output and tightens types · area: build-tooling
- [@escape.tech/graphql-armor](https://www.npmjs.com/package/@escape.tech/graphql-armor) — Security middleware adding depth, cost, alias and introspection protections to GraphQL servers · area: security
- [graphql-yoga](https://www.npmjs.com/package/graphql-yoga) — GraphQL server from The Guild supporting `@defer` and `@stream` · area: web-frameworks
- [Amazon API Gateway](https://aws.amazon.com/api-gateway/) — Managed API front door, now with response streaming · area: devops-infra
- [Apollo MCP Server](https://github.com/apollographql/apollo-mcp-server) — Exposes GraphQL operations as MCP tools for AI agents · area: ai-llm

## Worth learning next

- Add GraphQL Armor (or equivalent depth and cost limits) to any Node.js GraphQL server you run, and turn introspection off in production.
- Schema registries and breaking-change checks in CI (GraphQL Hive or Apollo GraphOS) as part of API versioning.
- Incremental delivery (`@defer`, `@stream`) and how it behaves behind API Gateway and Lambda.

## Source

- Issue on the web: https://www.graphqlweekly.com/issues/406
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cab315a193493b)
