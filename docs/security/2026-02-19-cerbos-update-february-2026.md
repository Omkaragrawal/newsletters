---
title: "Your Cerbos update for February 2026"
source: "Cerbos"
date: 2026-02-19
topic: security
tags: [authorization, agent-permissions, policy-as-code, compliance]
link: ""
gmail_thread: "19c75f11264ba37d"
---

## Summary

The monthly product newsletter from Cerbos, the open-source externalized authorization engine. This edition covers Cerbos Hub becoming available on-premise (including private cloud, air-gapped and hybrid setups), Cerbos PDP v0.51.0 with Admin API policy lifecycle features, richer audit logs and scope-handling fixes, ePDP rules that control which policies are shipped to which embedded clients, Hub Playground improvements and a query plan adapter for Convex. It also announces a partnership with Tailscale's Aperture to put policy checks in front of AI agents, a customer story (4G Capital cut about $250k a year by replacing its in-house authorization service) and several articles on runtime versus static authorization.

## Key takeaways

- Externalized authorization splits the system into a decision point (PDP), enforcement points in each service (PEP) and an administration point (PAP); the PDP can run as a sidecar, a service or an embedded WASM bundle (ePDP).
- For AI agents, the pattern is to route every model or tool call through a gateway that asks a policy engine whether this identity may take this action, so agents can only do what a policy explicitly allows.
- Static role grants decided at design time drift from reality; evaluating authorization at request time with context (resource attributes, time, risk) avoids silent privilege build-up.
- Regulated or air-gapped environments increasingly need the policy management plane self-hosted, not just the decision engine.
- Query plans let a PDP return a filter ("which records may this user see") that an adapter turns into a database query, instead of checking rows one by one.

## Links

- [Cerbos Hub is now available on-premise](https://www.cerbos.dev/blog/cerbos-hub-now-available-on-premise) — Announcement of a self-hosted Hub for data-residency, regulated and air-gapped deployments, with central governance across workloads. (not read: fetch limit)
- [Fine-grained authorization for AI agents with Cerbos and Aperture by Tailscale](https://cerbos.dev/blog/fine-grained-authorization-for-ai-agents-with-cerbos-and-aperture-by-tailscale) — How Tailscale's Aperture AI gateway calls Cerbos to decide whether an agent may perform an action. (not read: fetch limit)
- [Cerbos PDP v0.51.0: Policy lifecycle management, audit enhancements, and scopes](https://cerbos.dev/blog/cerbos-pdp-v0-51-0-policy-lifecycle-management-audit-enhancements-and-scopes) — Release post: new Admin API capabilities for managing policies, audit entries that carry request context, and more consistent scope handling in the evaluation engine. (not read: fetch limit)
- [Cerbos v0.51.0 release notes](https://docs.cerbos.dev/cerbos/0.51.0/releases/v0.51.0) — Full changelog for the release. (not read: fetch limit)
- [When authorization is static, risk accumulates silently](https://www.cerbos.dev/blog/risks-of-static-authorization) — Argues that access rules fixed at design time drift as systems change, and makes the case for runtime, context-aware decisions. (not read: fetch limit)
- [Cerbos Hub on-premises deployment docs](https://docs.cerbos.dev/cerbos-hub/on-premises) — Documentation for running Hub in your own infrastructure. (not read: fetch limit)
- Other items in the issue (ePDP rules, Hub Playground updates, the Convex query plan adapter, an aviation policy-mapping guide, a shared authorization layer guide, CISO challenges for 2026, an externalized authorization ebook and the 4G Capital case study) are only reachable through tracking links in the email. (not read: failed)

## Packages and tools

- [Cerbos](https://github.com/cerbos/cerbos) — Open-source policy decision point for externalized, context-aware authorization; v0.51.0 adds Admin API policy lifecycle features and audit context. · area: security
- [Cerbos Hub](https://www.cerbos.dev/product-cerbos-hub) — Managed or now self-hosted control plane to author, test and distribute Cerbos policies, including embedded PDP bundles. · area: security
- [Aperture by Tailscale](https://tailscale.com/docs/aperture/integrate/cerbos) — Tailscale's AI access gateway, which can delegate agent authorization decisions to Cerbos. · area: security
- [Convex](https://www.convex.dev/) — Backend platform with a reactive database; Cerbos added a query plan adapter for it. · area: databases-orms

## Worth learning next

- PDP/PEP/PAP design and where to place authorization checks in a Node.js service (middleware versus data layer filters).
- Policy-as-code engines compared: Cerbos, OPA/Rego, OpenFGA (relationship-based) and the OpenID AuthZEN standard API.
- Authorizing AI agent tool calls by identity and action, not just by API key.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c75f11264ba37d)
