---
title: "Do You Need Staging in 2026?"
source: "Refactoring"
date: 2026-10-07
topic: devops-observability
tags: [staging, deployments, feature-flags, preview-environments, ci-cd]
link: "https://refactoring.fm/p/do-you-need-staging-in-2026"
gmail_thread: "1a1155ce24281836"
---

## Summary

Luca Rossi revisits his viral 2022 argument that shared staging environments often do more harm than good, asking whether AI-driven code throughput makes staging more or less valuable. The email recaps the original thesis and lists the new sections (what still holds, what AI changes, guardrails before merge, ephemeral preview environments, observability and controls, a final checklist) before cutting off; it is written in partnership with Upsun (free preview only).

## Key takeaways

- Staging is usually unreliable because full parity with production (data volume, instance sizes, every service) is expensive, so teams cut corners and it lies.
- An extra release stage slows delivery: waiting for the environment, batching features, morning-only deploys, and "whose change broke staging?".
- The 2022 alternative still applies: small diffs, strong automated tests, feature flags, canary/progressive delivery and real production observability, so prod problems are small and caught fast.
- Preferred extras: on-the-fly preview environments for features needing product review, and cloud dev environments closer to prod than a laptop.
- The 2026 update frames AI as more throughput plus worse environment drift, pushing guardrails upstream of merge and treating prod controls as the safety net.

## Links

- [Do You Need Staging in 2026?](https://refactoring.fm/p/do-you-need-staging-in-2026) — The post itself; it links back to the 2022 article "Do you really need a Staging environment?" and to the sponsor (link not kept: tracking redirect).

## Packages and tools

- [Upsun](https://upsun.com/) — Platform for Git-native, per-branch environments; the piece's partner. · area: devops-infra

## Worth learning next

- Per-PR ephemeral environments on Kubernetes or AWS for a Node.js service.
- Feature flags plus canary releases as a replacement for a shared staging gate.

## Source

- Issue on the web: https://refactoring.fm/p/do-you-need-staging-in-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1155ce24281836)
