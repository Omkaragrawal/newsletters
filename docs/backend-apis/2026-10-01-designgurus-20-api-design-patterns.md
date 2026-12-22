---
title: "Beyond REST: 20 API Design Patterns for System Design Interviews"
source: "System Design Nuggets"
date: 2026-10-01
topic: backend-apis
tags: [api-design, rest, pagination, idempotency, versioning, system-design-interview]
link: "https://designgurus.substack.com/p/20-api-design-patterns-every-engineer"
gmail_thread: "1a0f511dcfb3585d"
---

## Summary

A long guide that sorts twenty API design patterns into ten core ones every engineer should know and ten advanced ones that show up in senior and staff interviews. Each pattern is framed as the problem it solves, the mechanism and the trade-off it adds. The email covers the first five core patterns in full (REST resource modelling, versioning, pagination, consistent error responses and idempotency keys); the rest (gateways, webhooks, GraphQL, circuit breakers and more) is only on the web post.

## Key takeaways

- Use cursor pagination keyed on (created_at, id) for feeds that change while users page through them; offset pagination skips or repeats rows on inserts and gets slow at large offsets because the database scans and discards rows.
- Every state-changing endpoint should accept an `Idempotency-Key` header: the server stores the key with the first result (for example for 24 hours) and returns that stored result on a retry instead of executing twice.
- Return RFC 7807 Problem Details (type URI, title, status, detail, instance, plus a trace id) from every endpoint so clients parse one error shape everywhere.
- Bump the API version only for breaking changes; additive fields and endpoints stay compatible. Retire old versions with `Deprecation` and `Sunset` headers and a 6 to 12 month sunset window.
- REST models resources well but actions badly; actions are usually expressed as POST to a sub-resource such as `/payments/{id}/capture`.
- An opaque server-generated page token (Google style) lets the server change its pagination strategy without breaking clients.

## Worth learning next

- Implementing an idempotency-key store in a Node.js payment API (Redis or Postgres, TTL, concurrent duplicate requests)
- Keyset pagination with composite indexes in PostgreSQL

## Source

- Issue on the web: https://designgurus.substack.com/p/20-api-design-patterns-every-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f511dcfb3585d)
