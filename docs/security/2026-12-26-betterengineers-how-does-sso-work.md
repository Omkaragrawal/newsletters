---
title: "How Does SSO Work?"
source: "Better Engineering from Better Engineers"
date: 2026-12-26
topic: security
tags: [sso, authentication, saml, oidc, mfa]
link: "https://betterengineers.substack.com/p/how-does-sso-work"
gmail_thread: "1a2b29d5632666d3"
---

## Summary

A short explainer of single sign-on. It separates the Identity Provider (Google, Okta, Azure AD), which actually verifies the user, from Service Providers (the apps), which trust the IdP's signed statement instead of checking passwords themselves. It walks through the redirect-based login flow, compares SAML and OpenID Connect, and covers the upside (passwords never reach apps, one switch to offboard someone) and the downside (the IdP becomes a single point of failure and of trust).

## Key takeaways

- The SP never sees the password: it redirects the browser to the IdP, receives a signed SAML assertion or OIDC token back, verifies the signature with the IdP's public key, and only then creates its own session.
- SAML (XML, common in enterprise apps) and OIDC (JSON/JWT on top of OAuth2, the default for newer apps) solve the same problem; OIDC is simply easier to work with.
- Offboarding becomes one action: disabling the IdP account cuts access to every connected app at once.
- The IdP is a single point of failure (down IdP means every app is effectively down) and of trust (stolen IdP credentials or session tokens open everything), which is why MFA belongs at the IdP as a requirement, not an add-on.

## Links

- [How Does SSO Work?](https://betterengineers.substack.com/p/how-does-sso-work) — The post itself, read from the email; it has no other content links.

## Packages and tools

- [Okta](https://www.okta.com/) — Hosted identity provider used as an SSO example. · area: security
- [Microsoft Entra ID (Azure AD)](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-id) — Microsoft's identity provider, named as an IdP example. · area: security

## Worth learning next

- Implement OIDC login in a Node.js service (authorization code flow with PKCE) and verify ID tokens against the IdP's JWKS.
- Plan for IdP outages: session lifetimes, break-glass accounts and what happens to long-lived tokens.

## Source

- Issue on the web: https://betterengineers.substack.com/p/how-does-sso-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b29d5632666d3)
