---
title: "Feature management in the age of AI"
source: "Refactoring"
date: 2026-12-16
topic: devops-observability
tags: [feature-flags, progressive-delivery, ci-cd, ai-coding, release-engineering]
link: "https://refactoring.fm/p/how-to-separate-deploy-and-release"
gmail_thread: "1a27e869eaa67873"
---

## Summary

Luca Rossi (with LaunchDarkly's CPO, as a sponsored partner) argues that as agents push far more code, each change gets less human attention, so separating deploy from release with feature flags matters more than ever. The piece covers a traffic-light scheme for which changes need human approval, how to avoid flag debt, building vs buying a flag system, and a release-process checklist.

## Key takeaways

- For every released change, ask three questions: can you control who sees it, measure it on its own, and switch it off without touching anything else? If yes, a mistake in agent-written code stays a small, reversible event instead of an incident.
- Classify changes by blast radius: green (copy, internal tools, small UI fixes) ships on its own; yellow ships behind a flag with automatic rollback and someone watching; red (payments, auth, data migrations) needs a human to approve the rollout. The classification itself can be automated, starting as recommendations.
- Fight flag debt in the same loop: when a flag is created, open the PR that removes it; cap the number of temporary flags (adding one means removing one, checked at PR time); separate permanent from temporary flags by naming.
- A home-grown flag service is easy to start but prone to scope creep (A/B tests, targeting, audit logs) and becomes one of the highest-throughput, most critical services you run; buy it unless it's your edge.
- Flags now apply to agents too: change an agent's model, system prompt and tool access at runtime without redeploying.

## Links

- [Feature management in the age of AI](https://refactoring.fm/p/how-to-separate-deploy-and-release) — The post itself: deploy vs release, where humans sit in the loop, flag debt, build vs buy and a five-question release checklist.
- [We are still not giving agents good context](https://refactoring.fm/p/we-are-still-not-giving-agents-good) — Earlier Refactoring piece on how AI volume affects code review and context. (not read: from issue text)
- [How AI is changing CI/CD](https://refactoring.fm/p/how-ai-is-changing-cicd) — Earlier piece on upgrading CI/CD pipelines for agent-scale change volume. (not read: from issue text)
- [Feature flags (2022)](https://refactoring.fm/p/feature-flags) — The author's original case for flags and shipping small and often. (not read: from issue text)
- [Do You Need Staging in 2026](https://refactoring.fm/p/do-you-need-staging-in-2026) — Argues small diffs, flags, progressive delivery and production observability beat relying on staging. (not read: from issue text)
- [The Era of the Software Factory](https://refactoring.fm/p/the-era-of-the-software-factory) — Conversation on designing the production system as a whole rather than optimizing individual developers. (not read: from issue text)

## Packages and tools

- [Unleash](https://www.getunleash.io/) — Open-source feature flag platform you can self-host. · area: devops-infra
- [GrowthBook](https://www.growthbook.io/) — Open-source feature flags and experimentation platform. · area: devops-infra
- [LaunchDarkly](https://launchdarkly.com/) — Hosted feature management (the sponsor): flags with progressive rollouts and automated rollback, runtime control of agent model, prompt and tools, and PR risk classification. · area: devops-infra

## Worth learning next

- Add a percentage rollout plus kill switch to a Node.js service with an open-source flag SDK, and wire automatic rollback to an error-rate metric.
- A CI check that enforces a cap on temporary flags and requires a removal PR per new flag.

## Source

- Issue on the web: https://refactoring.fm/p/how-to-separate-deploy-and-release
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27e869eaa67873)
