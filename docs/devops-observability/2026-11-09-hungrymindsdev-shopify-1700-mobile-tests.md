---
title: "Shopify runs 1,700 mobile tests in 4 minutes"
source: "Hungry Minds"
date: 2026-11-09
topic: devops-observability
tags: [testing, ci-cd, coding-agents, postgres, digest]
link: "https://hungrymindsdev.substack.com/p/shopify-runs-1700-mobile-tests-in"
---

## Summary
This weekly digest leads with Shopify's Reflex architecture: native Swift and Kotlin apps share a UI-free core whose ViewModels take actions and expose state as JSON, so one behavior test suite runs against both platforms without simulators. Shopify reports more than 1,700 such tests running in about four minutes in CI, giving humans and coding agents a fast feedback loop. Shorter items cover Cloudflare's targeted DNS rebuilds, Wise's automatic payment-vendor switching, OpenAI's Git backend, fencing a possibly-alive Postgres primary, and a TypeScript tip on fixtures that fail loudly.

## Key takeaways
- Separating app logic from presentation and exposing a small action/state contract makes behavior testable without rendering UI.
- Sharing tests (not implementation) across two platforms catches drift between them; fixtures replace only network and device boundaries.
- This gray-box layer checks state, not pixels, so it complements rather than replaces UI tests.
- Making behavior observable through a CLI or contract is what lets coding agents verify their own changes quickly.
- Cloudflare cut DNS build delay in half and memory by 85% by planning targeted rebuilds and batching updates per zone.
- Test fixtures that should always be valid should throw immediately on bad setup instead of passing undefined into tests.

## Worth learning next
- Apply the same idea to a Node.js backend: expose service behavior through a thin action/state interface and run fast contract tests in CI.
- Read up on fencing in database failover (STONITH, fencing tokens) to avoid split-brain with Postgres replicas.
