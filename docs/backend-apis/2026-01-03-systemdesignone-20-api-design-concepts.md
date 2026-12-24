---
title: "If I had to start with API Design in 2026, I'd learn these 20 concepts"
source: "System Design One"
date: 2026-01-03
topic: backend-apis
tags: [api-design, rest, rate-limiting, idempotency, pagination, webhooks]
link: ""
gmail_thread: "19b83d178617ed1c"
---

## Summary

A short glossary-style issue (bundled with a subscription offer) listing 20 concepts to learn first for API design: endpoints, HTTP methods, request-response, status codes, authentication versus authorization, access tokens and OAuth 2.0, rate limiting versus throttling, pagination, caching, idempotency, webhooks, versioning, OpenAPI, REST versus GraphQL, API gateways, microservices and consistent error handling. Each gets a one-line definition, which makes it a quick checklist rather than a deep dive.

## Key takeaways

- Rate limiting rejects requests past a quota in a time window; throttling slows or briefly holds excess requests instead of rejecting them outright — pick deliberately and document which one clients will see.
- Idempotency (same request repeated gives the same result) is what makes client retries safe; design POSTs that create money movements or orders with idempotency keys.
- Authentication proves who the caller is; authorization decides what they may do; OAuth 2.0 delegates limited access without sharing passwords, and short-lived access tokens carry that proof on each request.
- Webhooks push events to consumers instead of making them poll, so they need retries, signatures and idempotent receivers.
- Versioning, an OpenAPI description and one consistent error format are the cheapest ways to change an API without breaking clients.
- An API gateway is the single entry point that centralises routing plus cross-cutting concerns like auth and rate limits.

## Packages and tools

- [OpenAPI](https://www.openapis.org/) — Machine-readable API description standard used to generate docs and client code · area: http-networking
- [OAuth 2.0](https://oauth.net/2/) — Authorization framework for delegated, limited access without sharing passwords · area: security
- [GraphQL](https://graphql.org/) — Query language letting clients request exactly the fields they need, an alternative to REST endpoints · area: http-networking

## Worth learning next

- Idempotency keys and safe retries for webhook consumers in a Node.js payment or data pipeline.
- Rate limiting versus throttling at an API gateway (token bucket, sliding window) and how to signal it with 429 and `Retry-After`.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b83d178617ed1c)
