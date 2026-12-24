---
title: "mobile system design was HARD until I learned these 53 concepts"
source: "System Design One"
date: 2026-06-22
topic: system-design
tags: [mobile, backend-for-frontend, api-versioning, feature-flags, expand-contract]
link: "https://newsletter.systemdesign.one/p/system-design-mobile"
gmail_thread: "19eef0d381b78556"
---

## Summary

Part 3 of a premium series on mobile system design, written by a guest author, covering how production apps are structured and operated. The issue lists 14 concepts (modular architecture, BFF, versioning, feature flags, deep linking, navigation, permissions, accessibility, i18n, graceful degradation, location, crash reporting, crash-free rate as an SLI, staged rollouts), but the free email only covers the first four in depth before the paywall. Each concept is explained with how it works, a real-world example and its trade-offs.

## Key takeaways

- Mobile clients can't be force-updated, so the backend must serve several app versions at once: version APIs (`/v1/users`, `/v2/users`, or per-request versions like Stripe) and evolve fields with expand-contract (add new, migrate clients, remove old only when old versions are gone).
- A Backend for Frontend gives each client type one aggregated, trimmed response instead of five service calls on the device, saving latency and battery; keep business logic in the owning services so the BFF stays a thin aggregation layer.
- Feature flags and remote config let you ship code dark and turn features on or off without a store review (which can take up to 3 days); give every flag an owner, purpose and expiry so dead flags don't pile up.
- Feature-based modules (auth, feed, checkout) with narrow public interfaces speed up builds and let teams work in parallel; watch the module dependency graph for cycles, and put shared concerns (analytics, navigation, design system) in a core module.
- Retrofitting modularity into a large existing app is hard, so set module boundaries early.

## Links

- [Part 2: mobile system design concepts](../system-design/2026-05-07-systemdesignone-mobile-system-design-concepts-part-2.md) — Earlier part of the same series, already in this knowledge base (offline-first, sync, retries).

## Packages and tools

- [Firebase Remote Config](https://firebase.google.com/docs/remote-config) — Hosted remote configuration and feature-flag service for changing app behaviour without a release. · area: devops-infra

## Worth learning next

- Designing a BFF in Node.js for a mobile client: aggregation, response shaping and keeping it thin.
- API versioning strategies (URL vs header vs date-pinned like Stripe) and running expand-contract migrations safely.
- Feature-flag lifecycle management and staged rollouts tied to SLIs such as crash-free rate.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/system-design-mobile
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eef0d381b78556)
