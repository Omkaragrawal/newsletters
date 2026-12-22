---
title: "API design was HARD until I learned these 33 concepts"
source: "The System Design Newsletter"
date: 2026-10-03
topic: backend-apis
tags: [api-design, jwt, timeouts, openapi, microservices, throttling]
link: "https://newsletter.systemdesign.one/p/api-concepts-for-software-engineers"
gmail_thread: "1a101b0dd4f123c3"
---

## Summary

Part 2 of the API design glossary, with the same what, analogy, trade-off and why-it-matters format. The free teaser covers JWTs, throttling, endpoints, request-response, headers, OpenAPI, timeouts and microservices; WebSockets, CORS, TLS, filtering and sorting, retries with backoff, load balancing, circuit breakers and error handling are for paid members. A sponsor slot promotes a webinar.

## Key takeaways

- JWTs are signed, not encrypted: anyone holding one can read its claims, and you cannot easily revoke it, so keep expiry short, keep secrets out of the payload and renew with a refresh token.
- Rate limiting rejects with 429; throttling accepts and delays. Queued requests still hold connections, so cap the queue and alert on added delay, not only on errors; document which one you do.
- Long work should not block a request: accept it, return 202 and finish in the background, or use webhooks or WebSockets.
- Set both connect and read timeouts on every outbound call, above your p99; without them, hung downstreams tie up threads and pool slots until your healthy service falls over too. Default client timeouts are usually wrong.
- Generate the OpenAPI spec from code, or test code against the spec; a hand-written spec drifts within weeks and a spec that lies is worse than none.
- Microservices turn in-memory calls into network calls that can time out, duplicate or vanish; start with a monolith and split when the pain is real. Name endpoints with plural nouns and keep verbs in the HTTP method.

## Packages and tools

- [Swagger UI](https://swagger.io/tools/swagger-ui/) — Renders OpenAPI specs as interactive documentation (Redoc and Stoplight are alternatives). · area: web-frameworks
- [Envoy](https://www.envoyproxy.io/) — Proxy named for implementing throttling and rate limits. · area: http-networking

## Worth learning next

- Timeouts and `AbortSignal.timeout()` with undici/fetch in Node.js
- Generating OpenAPI from Zod or TypeBox schemas in a Fastify app

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/api-concepts-for-software-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a101b0dd4f123c3)
