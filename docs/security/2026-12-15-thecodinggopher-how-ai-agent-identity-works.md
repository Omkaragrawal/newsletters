---
title: "How AI Agent Identity Actually Works"
source: "The Coding Gopher"
date: 2026-12-15
topic: security
tags: [agent-security, oauth, jwt, mcp, authorization]
link: "https://thecodinggopher.substack.com/p/how-ai-agent-identity-actually-works"
gmail_thread: "1a27aa81d2df5c61"
---

## Summary

Starting from an RSA survey (78.6% of organisations need an hour or more to revoke a compromised agent's access, or can't) and Google Workspace giving shared agents their own accounts, the post lays out the identity stack for AI agents. It covers acting-as-the-user versus the agent as its own principal, the delegation path through a token service using OAuth 2.0 Token Exchange (RFC 8693), the claims in a delegated token, the five checks an MCP resource server runs on every call, approval gates, a kill switch, and a 45-line Python demo with PyJWT.

## Key takeaways

- Give every agent its own identity and a named human owner; with a shared API key you can't attribute actions or revoke one agent without breaking every script that uses the key. RSA found 22% of orgs that revoke within an hour had an agent incident, versus 70% of those needing over a week.
- A delegated token puts the user in `sub`, the agent in `act.sub` (RFC 8693), one server in `aud` (RFC 8707 `resource`), a task-sized `scope` that can only narrow the user's, and a lifetime of minutes.
- Resource servers check signature and issuer, audience, expiry, scope and the kill-switch flag on every call; return 401 for bad tokens and 403 `insufficient_scope` to trigger step-up.
- Never pass the user's upstream token through the agent: the MCP spec says servers must not accept or transit tokens not issued for them; exchange for an audience-bound token instead.
- A kill switch needs one flag per agent checked by both the token service (no new tokens) and every resource server (in-flight tokens fail now), plus short lifetimes; time it in staging like a backup restore.
- Identity isn't enough: gate actions by blast radius (reads run, internal writes are audited, external sends and spending wait for a human, the rest is denied), because prompt injection can ride a valid token.

## Links

- [How AI Agent Identity Actually Works](https://thecodinggopher.substack.com/p/how-ai-agent-identity-actually-works) — The post itself; its links are course promotion only. It walks through the RSA numbers, Google's personal and team agents, the token exchange, the resource-server checks, approval gates, the kill switch and failure modes.

### Referenced in the text

- [RFC 8693: OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693) — Defines exchanging a subject token (and optional actor token) for a new token, with the `act` and `may_act` claims. (not read: from issue text)
- [RFC 8707: Resource Indicators for OAuth 2.0](https://www.rfc-editor.org/rfc/rfc8707) — The `resource` parameter that binds a token to one server. (not read: from issue text)
- [RFC 9728: OAuth 2.0 Protected Resource Metadata](https://www.rfc-editor.org/rfc/rfc9728) — Metadata a resource server points to in its `WWW-Authenticate` header. (not read: from issue text)
- [RFC 9207: OAuth 2.0 Authorization Server Issuer Identification](https://www.rfc-editor.org/rfc/rfc9207) — The `iss` parameter clients must validate in authorization responses. (not read: from issue text)
- [MCP authorization specification](https://modelcontextprotocol.io/specification/latest/basic/authorization) — The rules for MCP servers as OAuth 2.1 resource servers, including audience checks and no token passthrough. (not read: from issue text)

## Packages and tools

- [PyJWT](https://pypi.org/project/PyJWT/) — Python JWT library used in the token exchange and resource-server demo · area: security
- [Google Cloud Identity](https://cloud.google.com/identity) — Directory where admins can manage Workspace agent identities · area: security
- [Microsoft Entra ID](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-id) — Identity platform also usable for managing agent identities · area: security
- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol for agent tool servers whose HTTP auth follows OAuth 2.1 · area: ai-llm

## Worth learning next

- Implementing RFC 8693 token exchange with Keycloak or a Node.js STS (jose)
- Securing a Node.js MCP server as an OAuth resource server
- Token introspection versus short-lived JWTs for revocation

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-ai-agent-identity-actually-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27aa81d2df5c61)
