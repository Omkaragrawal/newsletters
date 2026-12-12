---
title: "5 Biggest API Design Mistakes"
source: "The Coding Gopher"
date: 2026-11-18
topic: backend-apis
tags: [api-design, rest, versioning, pagination, error-handling]
link: "https://thecodinggopher.substack.com/p/5-costly-api-design-mistakes-to-avoid"
gmail_thread: "1a1eb86da4e9c877"
---

## Summary

Covers five API design shortcuts that look harmless at launch but turn into breaking changes once several consumers depend on them. The common thread: every decision becomes a contract the moment someone writes client code against it, so ask what an endpoint looks like with ten consumers before shipping it.

## Key takeaways

- Model endpoints on consumer workflows, not on database tables; a schema refactor should never be an external breaking change.
- Pick a versioning strategy (URI, header/media-type, or additive-only) before the first external consumer, and be explicit about what is additive vs breaking (renamed/removed fields, type changes, new required fields).
- Use one error envelope everywhere with a machine-readable `code`, a human `message` and optional `field`, plus consistent status codes (400, 401/403, 404, 429, 5xx only for real server faults); never leak stack traces.
- Wrap list responses in `{ data, pagination }` from day one; cursor pagination survives concurrent inserts/deletes better than offset.
- Avoid chatty APIs that need many round trips per screen; offer composite endpoints (`?include=items,shipment`) or a GraphQL/BFF layer, without swinging to huge nested payloads.

## Links

- [Semantic Versioning 2.0.0](https://semver.org/) — The specification the article points to for versioning rules. It says to bump the major number for incompatible API changes, the minor number for backward-compatible features and the patch number for backward-compatible fixes, with optional pre-release and build labels.

## Packages and tools

- [Postman](https://www.postman.com/) — API client and testing platform, mentioned as the place an API seems to work fine before real consumers arrive. · area: testing
- [GraphQL](https://graphql.org/) — Query language and runtime for APIs, suggested as a layer in front of REST services when many clients need different data shapes. · area: web-frameworks

## Worth learning next

- Cursor/keyset pagination implementation in Postgres and how to encode opaque cursors.
- RFC 9457 problem-details error format and how to enforce it in an Express/Fastify error handler.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/5-costly-api-design-mistakes-to-avoid
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1eb86da4e9c877)
