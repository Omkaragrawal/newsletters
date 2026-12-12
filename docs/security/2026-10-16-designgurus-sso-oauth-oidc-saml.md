---
title: "How Modern Login Systems Work: SSO vs OAuth vs OIDC vs SAML"
source: "System Design Nuggets"
date: 2026-10-16
topic: security
tags: [authentication, authorization, oauth, oidc, sessions]
link: "https://designgurus.substack.com/p/how-modern-login-systems-work-sso"
gmail_thread: "1a14521f65ce6a43"
---

## Summary

The post sets out to separate four identity terms engineers often mix up: SSO, OAuth 2.0, OIDC and SAML. It points out the overlap (OAuth is used to implement SSO, OIDC is built on OAuth, SAML reaches similar goals by a different mechanism) and the real mistakes that confusion causes, such as treating an OAuth access token as proof of identity or offering only OIDC to an enterprise customer that supports only SAML. The email covers SSO in full: it is a user-experience goal rather than a protocol, built on an identity provider, service providers and the user, with the identity provider's own session making repeat logins silent. It is cut off just as the OAuth 2.0 section begins, so the OAuth, OIDC and SAML details are not in this note.

## Key takeaways

- SSO is the goal (log in once, use many apps); OAuth, OIDC and SAML are mechanisms that can deliver it.
- The identity provider authenticates the user and issues an assertion (XML for SAML, a JWT for OIDC); the service provider validates it and creates its own session.
- Silent login to further apps works because the identity provider keeps its own session cookie on its domain.
- Logging out of one app leaves the identity provider session alive, so users can walk straight back in.
- Single Logout propagates logout to every service provider but is hard to get right; identity provider session timeouts are the usual backstop.
- OAuth 2.0 is an authorization framework for delegated access, not authentication, so an access token alone should not be taken as proof of who the user is.

## Links

- [How Modern Login Systems Work: SSO vs OAuth vs OIDC vs SAML](https://designgurus.substack.com/p/how-modern-login-systems-work-sso) — The article itself, which has no outbound content links. It explains SSO as a goal delivered through an identity provider and its session, then begins on OAuth 2.0 as delegated authorization; the OAuth, OIDC and SAML detail sits behind the paywall.

## Packages and tools

- [Okta](https://www.okta.com/) — Commercial identity provider given as a typical SSO hub that authenticates users for many apps · area: security
- [Microsoft Entra ID](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-id) — Microsoft's identity provider (formerly Azure AD), named as a common enterprise SSO source · area: security
- [Google Workspace](https://workspace.google.com/) — Google's suite whose accounts act as the identity provider for apps that offer Google sign-in · area: security
- [Auth0](https://auth0.com/) — Developer-focused identity platform cited as an identity provider for OAuth and OIDC logins · area: security
- [Ping Identity](https://www.pingidentity.com/) — Enterprise identity provider listed among SAML and OIDC providers · area: security

## Worth learning next

- Implement OIDC login in a Node.js API (authorization code flow with PKCE) and validate ID tokens properly, keeping them separate from access tokens.
- Read how SAML assertions are signed and validated, for enterprise SSO integrations.

## Source

- Issue on the web: https://designgurus.substack.com/p/how-modern-login-systems-work-sso
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14521f65ce6a43)
