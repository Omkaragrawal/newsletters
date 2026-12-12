---
title: "Deployment Patterns in System Design: 10 Strategies and Their Trade-offs"
source: "System Design Nuggets"
date: 2026-11-10
topic: devops-observability
tags: [deployments, blue-green, canary-deployment, kubernetes, system-design]
link: "https://designgurus.substack.com/p/top-10-deployment-patterns-every"
gmail_thread: "1a1c46a35fd8c33d"
---

## Summary
A survey of deployment strategies built around three questions: how many users a bad release can hurt (blast radius), how quickly you notice, and how quickly you can undo it. It separates deploying (code on servers) from releasing (users seeing it). The email covers Recreate, Rolling and Blue-Green in depth before cutting off at Canary, so this note covers only the free part of the post.

## Key takeaways
- Judge every strategy on blast radius, detection speed and rollback speed rather than on how modern it sounds.
- Deploy and release are separate steps; keeping them apart (flags, traffic switches) is what makes safe rollouts possible.
- Recreate (stop all, start all) is simple but causes downtime, which suits only internal tools or maintenance windows.
- Rolling updates replace instances in batches, tuned in Kubernetes with maxUnavailable and maxSurge and gated by readiness probes.
- During a rolling update old and new versions serve at the same time, so APIs and message formats must stay backward compatible.
- Blue-Green gives a near-instant rollback by switching traffic back, at the cost of running double infrastructure.
- Blue-Green's weak spot is the shared database: schema changes must work for both versions, and switching at the load balancer or service mesh beats DNS, which caches.

## Links

- [Deployment Patterns in System Design: 10 Strategies and Their Trade-offs](https://designgurus.substack.com/p/top-10-deployment-patterns-every) — The post itself. The web page is fully paywalled, so this was read from the email, which covers the three questions, Recreate, Rolling and Blue-Green before stopping at Canary; the post cites no outside sources.

## Packages and tools

- [Jenkins](https://www.jenkins.io/) — Open-source CI/CD automation server; used as the example of shipping with no real deployment strategy · area: devops-infra
- [Kubernetes](https://kubernetes.io/) — Container orchestration platform; does rolling updates by default, tuned with maxUnavailable and maxSurge and gated by readiness probes · area: devops-infra

## Worth learning next
- Kubernetes Deployment strategy fields (maxSurge, maxUnavailable, readiness and liveness probes) on a real Node.js service.
- Expand-contract database migrations so schema changes stay compatible across Blue-Green and rolling releases.
- Canary analysis with Argo Rollouts or Flagger, wired to Prometheus error-rate and latency metrics.

## Source

- Issue on the web: https://designgurus.substack.com/p/top-10-deployment-patterns-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c46a35fd8c33d)
