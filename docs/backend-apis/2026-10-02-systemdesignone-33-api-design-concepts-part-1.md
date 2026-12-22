---
title: "I struggled with \"API design\" until I learned these 33 concepts"
source: "The System Design Newsletter"
date: 2026-10-02
topic: backend-apis
tags: [api-design, rest, graphql, authentication, rate-limiting, caching]
link: "https://newsletter.systemdesign.one/p/api-concepts-every-software-engineer-should-know"
gmail_thread: "1a0fc5eaf3604ae8"
---

## Summary

Part 1 of a two-part glossary of API design concepts, each explained with how it works, an analogy, the trade-off and why it matters. The free teaser covers REST, GraphQL, authentication, authorization, rate limiting, caching and pagination; status codes, webhooks, idempotency, gateways, versioning, OAuth 2.0, gRPC and API keys are for paid members. A sponsor slot promotes a webinar.

## Key takeaways

- REST costs round trips and bandwidth (three calls for one screen, every field returned); keep resources small and use GraphQL when clients need to shape responses.
- GraphQL makes caching harder (every query is a POST to one URL) and one nested query can hammer the database; set a depth limit and a query cost budget from day one and plan for N+1 in resolvers.
- Authentication failure is a 401 (who are you), authorization failure is a 403 (known, but not allowed); check ownership at both the route and the data layer and test the negative cases.
- Rate limits return 429 with `Retry-After` and quota headers so good clients slow down; token bucket handles bursts better than a fixed window, and distributed counting adds shared state (usually Redis).
- Use `Cache-Control` for freshness and ETags for 304 revalidation; never cache a private response in a shared layer.
- Use cursors for feeds and offsets for admin tables; offset pages drift when rows are inserted mid-read.

## Packages and tools

- [OpenAPI](https://www.openapis.org/) — Specification format recommended alongside REST to keep the API contract readable. · area: web-frameworks
- [Apollo GraphQL](https://www.apollographql.com/) — GraphQL client and server tooling named as a common choice. · area: web-frameworks
- [Keycloak](https://www.keycloak.org/) — Open-source identity provider named for handling authentication. · area: security
- [Kong](https://konghq.com/) — API gateway with built-in rate limiting, alongside NGINX and Envoy. · area: http-networking

## Worth learning next

- Token bucket rate limiting in Express with Redis and Lua
- GraphQL query cost analysis and depth limiting

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/api-concepts-every-software-engineer-should-know
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fc5eaf3604ae8)
