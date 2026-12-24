---
title: "12 API Design Mistakes to Avoid in Production"
source: "System Design One"
date: 2026-01-22
topic: backend-apis
tags: [api-design, rest, idempotency, pagination, rate-limiting, api-versioning]
link: ""
gmail_thread: "19be66b77260fe45"
---

## Summary

A short checklist of twelve common REST API design mistakes that cause production pain: verb-style endpoints, ignoring HTTP method semantics, missing idempotency on payments and orders, no versioning, vague status codes, no pagination, slow filtering and sorting, late security, no rate limiting, poor caching, missing docs, and treating REST as dogma. Each mistake comes with a one-line fix. The rest of the mail is a paid-subscription sale.

## Key takeaways

- Make critical writes idempotent: a retried payment or order request must not charge twice, so use idempotency keys or a database unique constraint on the request id.
- Name endpoints after resources, not actions, and let GET, POST, PUT, PATCH and DELETE carry the verb; an API where everything is POST loses its semantics.
- Version from day one (URL path or Accept header) so changes don't break existing clients, and keep backward compatibility within a version.
- Use offset pagination only for small, simple lists; switch to cursor-based pagination for large or fast-changing datasets, and back filters and sorts with database indexes.
- Treat status codes and error bodies as part of the contract: consistent, actionable, and safe to expose (no stack traces or internals).
- Rate-limit every public API and return the limit headers plus 429 when the threshold is hit; add HTTP caching headers for frequent responses; document with OpenAPI.
- REST is a guideline: consistency and clarity across the API matter more than purity.

## Packages and tools

- [OpenAPI / Swagger](https://www.openapis.org/) — Specification and tooling for documenting endpoints with examples. · area: http-networking
- [OAuth 2.0](https://oauth.net/2/) — Delegated authorisation standard suggested for API security, alongside JWTs and API keys. · area: security

## Worth learning next

- Implementing idempotency keys in a Node.js payments API (store key, request hash and response; replay on retry).
- Cursor pagination with keyset queries in PostgreSQL and how to encode opaque cursors.
- Rate limiting algorithms (token bucket, sliding window) with Redis, and the `RateLimit-*` headers.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be66b77260fe45)
