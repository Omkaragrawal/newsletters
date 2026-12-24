---
title: "CI/CD with Robert Erez"
source: "The Pragmatic Engineer"
date: 2026-06-17
topic: devops-observability
tags: [ci-cd, gitops, feature-flags, progressive-delivery, platform-engineering, deployment-strategies]
link: "https://newsletter.pragmaticengineer.com/p/cicd-with-robert-erez"
gmail_thread: "19ed67ab703cd253"
---

## Summary

A Pragmatic Engineer podcast episode (about 75 minutes) with Robert Erez, principal engineer at Octopus Deploy and Gergely's former colleague on the Skype web team. They cover how teams ship software safely at scale: canary releases at Skype, why Kubernetes won, GitOps and its limits, platform teams, progressive delivery, rollbacks versus roll-forwards, feature flags, ephemeral and cloud development environments, self-hosted CI/CD and how AI changes the CI/CD trade-offs. The email lists ten takeaways, the timestamps and every reference.

## Key takeaways

- Roll forward, not back: with stateful systems (databases and migrations), rolling back code can leave it talking to a schema it no longer matches, so treat a failed v2 as a push to a fixed v3.
- GitOps is not really about Git: its four pillars are declarative, versioned and immutable, pulled not pushed, and continuously reconciled. The name has made teams cram everything into a repo, secrets included, which they shouldn't.
- Continuous delivery (every change tested and deployable, release on a button) is usually more valuable than continuous deployment of every commit to production.
- Feature toggles beat rollbacks as a safety net: switch the feature off to stop the bleeding, then debug calmly. But flags pile up, so schedule regular clean-up of fully rolled-out toggles.
- Pull-based GitOps has scale limits: thousands of clusters polling one repo can get throttled by it.
- Banks, financial bodies and governments will keep self-hosted, on-prem delivery because they need control over hardware, upgrades and downtime; platform teams pay off mainly in larger organisations.
- Ephemeral per-branch environments, spun up before merge and torn down after, are replacing shared test and staging environments and shorten feedback loops.
- When agents write most code, CI/CD priorities move from build speed to risk: a slower, more thorough test suite matters more than shaving ten minutes off a build that no human is waiting on.

## Links

### Related Pragmatic Engineer deep dives

- [Kubernetes and retiring at the top, with Kelsey Hightower](https://newsletter.pragmaticengineer.com/p/kubernetes-and-retiring-at-the-top) — Podcast on Kelsey Hightower's path from self-taught technician to Google Distinguished Engineer, his part in Kubernetes and cloud infrastructure, and his view that technology should serve people.
- [The past and future of modern backend practices](https://newsletter.pragmaticengineer.com/p/the-past-and-future-of-backend-practices) — How today's backend practices (virtualisation, cloud, deployments) evolved and where they are heading (not read: fetch limit).
- [Microsoft is dogfooding AI dev tools' future](https://newsletter.pragmaticengineer.com/p/microsoft-ai-dev-tools) — How Microsoft's own engineers use and test its AI coding agents, including where they fall short in real codebases (not read: fetch limit).
- [How Kubernetes is built, with Kat Cosgrove](https://newsletter.pragmaticengineer.com/p/how-kubernetes-is-built-with-kat) — Podcast with a Kubernetes release lead on the project's purpose, its Borg roots, architecture, how contributors are organised and protected, and the feature-proposal (KEP) process.
- [How Linux is built, with Greg Kroah-Hartman](https://newsletter.pragmaticengineer.com/p/how-linux-is-built-with-greg-kroah) — Podcast on how the Linux kernel is developed, maintained and released (not read: fetch limit).

### Mentioned in the episode

- [Canary deployments (AWS whitepaper)](https://docs.aws.amazon.com/whitepapers/latest/overview-deployment-options/canary-deployments.html) — Describes canary releases as a cautious form of blue/green: shift a small canary group of traffic to the new version first, then the rest, either in two steps or as a linear ramp.
- [Mitchell Hashimoto's new way of writing code](https://newsletter.pragmaticengineer.com/p/mitchell-hashimoto) — Podcast with HashiCorp's co-founder on HashiCorp's history, monetising open-source tools, working with the cloud providers and how AI agents changed his workflow.
- [GitOps (GitLab topic page)](https://about.gitlab.com/topics/gitops/) — GitLab's introduction to GitOps as infrastructure managed declaratively from version control (not read: fetch limit).
- [Skype (Wikipedia)](https://en.wikipedia.org/wiki/Skype) — Background on Skype, where Rob and Gergely worked on large-scale web deployments (not read: fetch limit).
- [The Phoenix Project](https://www.amazon.com/Phoenix-Project-DevOps-Helping-Business/dp/0988262592) — Book recommendation: the DevOps novel about IT, flow and helping the business win (not read: fetch limit).
- [Radical Candor](https://www.amazon.com/Radical-Candor-Kick-Ass-Without-Humanity/dp/1250103509) — Book recommendation on giving direct feedback while caring personally (not read: fetch limit).
- [Diaspora](https://www.amazon.com/Diaspora-Novel-Greg-Egan/dp/1597805424), [Schild's Ladder](https://www.amazon.com/Schilds-Ladder-Novel-Greg-Egan/dp/1597805440) and [The Clockwork Rocket](https://www.amazon.com/Clockwork-Rocket-Orthogonal-Book-One/dp/0575095148) — Greg Egan science-fiction novels Rob recommends (not read: fetch limit).

## Packages and tools

- [Octopus Deploy](https://octopus.com) — Deployment and release-orchestration platform, available self-hosted or as a cloud service. · area: devops-infra
- [Kubernetes](https://kubernetes.io) — Container orchestration platform that "won" the deployment-target war. · area: devops-infra
- [Docker](https://www.docker.com) — Container build and runtime tooling. · area: devops-infra
- [Terraform](https://developer.hashicorp.com/terraform) — HashiCorp's infrastructure-as-code tool. · area: devops-infra
- [Cursor](https://cursor.com) — AI code editor, discussed as part of AI's growing role in delivery workflows. · area: ai-llm

## Worth learning next

- Expand-contract (parallel change) database migrations so roll-forward stays safe on a Node.js + Postgres service.
- Argo CD or Flux for pull-based GitOps on Kubernetes, and where to keep secrets instead of the repo (External Secrets, Sealed Secrets).
- Progressive delivery with feature flags (for example OpenFeature) plus a flag-retirement routine.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/cicd-with-robert-erez
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed67ab703cd253)
