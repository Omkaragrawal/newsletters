---
title: "API Authentication Explained: Keys, JWTs, Access Tokens, and Refresh Tokens"
source: "System Design Nuggets"
date: 2026-09-20
topic: security
tags: [api-keys, authentication, jwt, api-security, system-design-interview]
link: "https://designgurus.substack.com/p/api-keys-vs-tokens-key-differences"
gmail_thread: "1a0bfa785c8bdd4e"
---

## Summary

The post explains why API keys and tokens, though both are strings in a header, are architecturally different: keys are opaque pointers to server-side records, tokens carry their claims with them. The email covers the API key half in full (generation, transmission, validation, authorization, properties, when to use) and is cut off just as the token half begins, so JWTs, access and refresh tokens are not covered here.

## Key takeaways

- Store only a hash of each API key, as with passwords, and show the raw key to the developer once; plaintext key storage means a database breach leaks every key.
- Send keys in the `Authorization: Bearer` header or a custom header such as `X-API-Key`, never in query strings, which end up in logs, browser history and referrer headers.
- API key auth is stateful: every request needs a lookup in a key store or cache, which can become a bottleneck and a single point of failure.
- Keys are long-lived by default, so a leak grants access until someone notices; in exchange, revocation is instant (delete the record and the next request gets 401).
- A key represents one identity with one permission set and cannot be scoped down for delegation without minting a new key.
- Use API keys for authenticating systems or developers (third-party integrations like Stripe or Twilio, public API access tied to billing and per-key rate limits, simple trusted internal calls), not end users.

## Links

- [API Authentication Explained: Keys, JWTs, Access Tokens, and Refresh Tokens](https://designgurus.substack.com/p/api-keys-vs-tokens-key-differences) — The post itself; the email stops at the start of Part 2 on tokens (not read: from issue text).

## Packages and tools

- [bcrypt](https://www.npmjs.com/package/bcrypt) — Slow password-hashing function suggested for hashing stored API keys · area: security

## Worth learning next

- Design API key issuance for a Node.js service: prefixing, hashing, caching lookups in Redis and per-key rate limits.
- Finish the comparison with JWT access tokens and refresh-token rotation, the part the email cut off.

## Source

- Issue on the web: https://designgurus.substack.com/p/api-keys-vs-tokens-key-differences
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0bfa785c8bdd4e)
