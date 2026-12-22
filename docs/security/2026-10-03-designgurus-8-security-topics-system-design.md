---
title: "Beyond Authentication: 8 Security Topics for System Design Interviews"
source: "System Design Nuggets"
date: 2026-10-03
topic: security
tags: [authentication, authorization, oauth, password-hashing, system-design-interview]
link: "https://designgurus.substack.com/p/security-in-system-design-8-areas"
gmail_thread: "1a0ff95add06b1ca"
---

## Summary

A guide to treating security as a design decision rather than a pen-test retrofit, organised around eight domains: authentication, authorization, encryption, network security, input validation, rate limiting and abuse prevention, secrets management and audit logging. The email covers authentication and authorization in depth and starts encryption; the rest is on the web post.

## Key takeaways

- Store passwords only as salted, deliberately slow hashes (bcrypt, Argon2, scrypt): bcrypt at cost 12 takes about 250 ms and limits a GPU attacker to roughly 100 guesses per second, versus about 10 billion per second for unsalted MD5. Per-password salts defeat rainbow tables.
- TOTP is HMAC-SHA1 over the shared secret and a 30-second time step; it can still be phished in real time. WebAuthn/passkeys sign a challenge bound to the origin, so a look-alike domain cannot replay them.
- OAuth 2.0 / OIDC authorization code flow: random `state` for CSRF protection, code exchanged server-side for tokens, PKCE for mobile and public clients.
- An interview-ready baseline: short-lived JWT access tokens (around 15 minutes) with refresh tokens in httpOnly cookies.
- Most breaches are broken authorization; IDOR/BOLA (`GET /api/orders/12345` with only an "is logged in" check) is fixed by verifying ownership of every object fetched by ID.
- Use RBAC by default and ABAC when decisions depend on context (department, time, classification); apply least privilege to every user, service account and API key to limit blast radius.

## Worth learning next

- OWASP API Security Top 10, starting with BOLA
- Implementing passkeys (WebAuthn) in a Node.js backend

## Source

- Issue on the web: https://designgurus.substack.com/p/security-in-system-design-8-areas
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ff95add06b1ca)
