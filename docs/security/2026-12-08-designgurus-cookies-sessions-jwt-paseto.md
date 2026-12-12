---
title: "Cookies, Sessions, JWT, and PASETO: How Web Authentication Actually Works"
source: "System Design Nuggets"
date: 2026-12-08
topic: security
tags: [authentication, jwt, sessions, cookies, csrf]
link: "https://designgurus.substack.com/p/cookies-sessions-jwt-and-paseto-how"
gmail_thread: "1a2563bc11aa52c8"
---

## Summary

Untangles the "cookies vs JWT" debate by showing the four terms sit at different layers: cookies are a transport, sessions are server-side state, and JWT and PASETO are token formats. The real decisions are where authentication state lives (server or token) and how it travels (cookie or header). The emailed part covers cookie security attributes and the server-side session model in depth.

## Key takeaways

- A cookie can carry a session ID, a JWT or a PASETO; a JWT can travel in a cookie or an `Authorization` header, so pick state location and transport separately.
- Cookie hardening: `HttpOnly` (blocks script theft via XSS), `Secure`, `SameSite` (browsers default to Lax), omit `Domain` to lock to one host, and use the `__Host-` prefix for the strictest rules.
- Automatic cookie attachment enables CSRF; defend with SameSite, anti-CSRF tokens on state-changing requests and Origin header checks.
- Sessions use an opaque random ID pointing at a server record; Redis is the usual production store (fast lookups, TTL expiry, shared across instances); avoid sticky sessions.
- Server sessions give instant revocation (log out everywhere, force logout after password change), which stateless tokens cannot do without extra machinery.
- Cookies are capped around 4 KB, which matters if you stuff a large token into one.

## Links

- [Cookies, Sessions, JWT, and PASETO: How Web Authentication Actually Works](https://designgurus.substack.com/p/cookies-sessions-jwt-and-paseto-how) — The article itself; its only outbound link is to the author's own beginner auth guide, so it is not listed. The free part separates transport (cookies) from state (sessions) and token formats (JWT, PASETO), covers cookie security attributes and CSRF, and starts on server-side sessions; the JWT, PASETO and decision sections are for paid subscribers.

## Packages and tools

- [Redis](https://redis.io/) — In-memory data store, named as the usual production session store because of fast lookups, TTL expiry and sharing across app instances. · area: databases-orms

## Worth learning next

- Refresh-token rotation and revocation lists when using JWTs in a Node.js API.
- PASETO vs JWT algorithm pitfalls (alg confusion, `none`) and how libraries like `jose` handle them.

## Source

- Issue on the web: https://designgurus.substack.com/p/cookies-sessions-jwt-and-paseto-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2563bc11aa52c8)
