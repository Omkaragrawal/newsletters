---
title: "JWT Authentication Explained: How It Works, Where It Fails, and When to Use It"
source: "System Design Nuggets"
date: 2026-10-28
topic: security
tags: [jwt, authentication, api-security, key-management]
link: "https://designgurus.substack.com/p/jwt-in-90-minutes-a-backend-engineers"
gmail_thread: "1a1822b627eb7ae7"
---

## Summary

The guide contrasts server-side sessions (an opaque id looked up on every request) with JSON Web Tokens, where the server hands the client signed claims that any service holding the right key can verify without a network call. It covers the three-part token structure, the registered claims, and the difference between symmetric (HS256) and asymmetric (RS256/ES256/EdDSA) signing. It stresses that a signed JWT is encoded, not encrypted, and shows how JWKS endpoints make key rotation workable. The email copy ends partway into the authentication-flow section, so the notes cover the first part of the article.

## Key takeaways

- A JWT is header.payload.signature in base64url; the signature covers both header and payload, so any change invalidates it.
- Signed JWTs (JWS) are readable by anyone holding them, so never put secrets or sensitive personal data in claims; JWE exists if you need confidentiality.
- Validate the registered claims: iss, sub, aud, exp, nbf, iat, and jti (useful for revocation and replay detection). Keep custom claims such as roles, scopes and tenant small.
- HS256 uses one shared secret: simple for one app, but every verifier can also forge tokens, and short secrets can be brute-forced offline.
- Use RS256/ES256 when several services verify: only the auth service holds the private key, so a compromised verifier cannot mint tokens.
- Publish public keys as a JWKS, select by the kid header, keep old keys until old tokens expire, cache keys, and rate-limit refreshes on unknown kids so fake kids cannot flood the key endpoint.

## Links

- [JWT Authentication Explained: How It Works, Where It Fails, and When to Use It](https://designgurus.substack.com/p/jwt-in-90-minutes-a-backend-engineers) — The article itself, which has no outbound content links. It compares sessions with JWTs, explains token structure, registered claims, symmetric and asymmetric signing and JWKS key rotation, and the paywall falls at the start of the authentication-flow section.

## Worth learning next

- Verifying JWTs in Node.js with a JWKS client (e.g. jose), pinning allowed algorithms and checking aud/iss.
- Short-lived access tokens with refresh-token rotation, and when server-side sessions are the better choice.

## Source

- Issue on the web: https://designgurus.substack.com/p/jwt-in-90-minutes-a-backend-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1822b627eb7ae7)
