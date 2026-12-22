---
title: "Week 16 : Multi-tenancy and Enterprise Features"
source: "System Design Course"
date: 2026-10-10
topic: architecture
tags: [multi-tenancy, saas, sso, quotas, billing]
link: "https://sdcourse.substack.com/p/week-16-multi-tenancy-and-enterprise"
gmail_thread: "1a1248444736ff42"
---

## Summary

A week-long module in a hands-on course that adds a tenant governance layer to a log platform: tenant registry with JWT-scoped ingest and search, per-tenant quotas, versioned tenant config, an onboarding/offboarding state machine, usage metering and billing, Google/Okta SSO and LDAP bind. The email gives the plan, core concepts and architecture (one FastAPI service coordinating seven engines) before cutting off (free preview only).

## Key takeaways

- Tenant ID is the isolation key: every log row, config entry and billing event carries `tenant_id`, enforced at the API layer the way Datadog does at its gateway.
- Per-tenant quotas (rate windows, storage caps, blocking on violation) stop one noisy neighbour from exhausting shared capacity.
- Versioned, schema-validated tenant config with change history lets you push policy changes (e.g. retention) without redeploying, like per-tenant feature flags.
- Lifecycle is a state machine: onboarding touches registry, quotas, config and billing in order; offboarding reverses it (suspend, final invoice, revoke keys, archive).
- SSO serves startups (Google OAuth) and LDAP/AD bind serves enterprises; issue the same JWT claim shape from both.

## Links

- [Week 16: Multi-tenancy and Enterprise Features](https://sdcourse.substack.com/p/week-16-multi-tenancy-and-enterprise) — The lesson itself; the email has no outbound content links.

## Packages and tools

- [FastAPI](https://fastapi.tiangolo.com/) — Python web framework hosting the platform's seven engines. · area: web-frameworks
- [SQLite](https://sqlite.org/) — Metadata store for tenants, config and billing in the lesson. · area: databases-orms

## Worth learning next

- Postgres row-level security keyed on tenant ID for a Node.js SaaS backend.
- Usage metering and idempotent billing events per tenant.

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-16-multi-tenancy-and-enterprise
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1248444736ff42)
