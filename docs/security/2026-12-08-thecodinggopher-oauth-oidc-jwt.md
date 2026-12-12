---
title: "OAuth 2.0 vs OpenID Connect vs JWT"
source: "The Coding Gopher"
date: 2026-12-08
topic: security
tags: [oauth, oidc, jwt, authentication, authorization]
link: "https://thecodinggopher.substack.com/p/oauth-vs-oidc-vs-jwt"
gmail_thread: "1a2524f39c191c5e"
---

## Summary

Untangles three often-confused terms: OAuth 2.0 grants an app delegated access to an API, OpenID Connect adds user login on top of it, and JWT is just a signed token format either can use. It walks through the authorization code flow with PKCE, the difference between ID and access tokens, and the full checklist for validating a JWT.

## Key takeaways

- OAuth answers "what may this app do?" (access token); OIDC answers "who is this user?" (ID token via the `openid` scope); JWT answers "how do we package claims so they can't be forged?".
- Authorization code + PKCE is the default for web, mobile and SPAs; OAuth 2.1 drops implicit and password grants. Check `state` on the callback to block CSRF; the `code_verifier` makes a leaked code useless.
- ID token is for your app (its `aud` is your client_id): read `sub`, create your own session, never send it to an API. Access token is for the API; treat it as opaque and forward it as a Bearer token.
- Classic bug: an API accepting any validly signed token from the IdP without checking `aud`.
- Validate JWTs fully: pin allowed `alg` (for example RS256/ES256), verify the signature with JWKS keys picked by `kid` (cache, refresh on unknown kid), check `iss`, `aud`, `exp`, `nbf` with small clock skew. Decoding is not verifying.
- JWTs can't be revoked before `exp`: keep access tokens short (5-15 minutes), rotate refresh tokens on each use, or use opaque tokens plus introspection when instant revocation matters.
- Service-to-service with no user: client credentials grant.

## Links

- [OAuth 2.0 vs OpenID Connect vs JWT](https://thecodinggopher.substack.com/p/oauth-vs-oidc-vs-jwt) — The post itself; it has no outbound content links. It separates OAuth 2.0 (delegated API access), OpenID Connect (login via ID tokens) and JWT (a signed token format), walks the authorization code flow with PKCE, contrasts ID and access tokens, and gives a full JWT validation checklist.

## Worth learning next

- Implementing JWKS-based verification in Node.js (for example with the `jose` library) and caching keys.
- Refresh-token rotation and reuse detection.
- AWS Cognito or another IdP's OIDC setup for a Node.js API.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/oauth-vs-oidc-vs-jwt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2524f39c191c5e)
