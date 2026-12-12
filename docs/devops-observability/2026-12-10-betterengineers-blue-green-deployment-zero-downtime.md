---
title: "Blue-Green Deployment: How to Ship With Zero Downtime"
source: "Better Engineering from Better Engineers"
date: 2026-12-10
topic: devops-observability
tags: [deployments, blue-green, zero-downtime, schema-migrations]
link: "https://betterengineers.substack.com/p/blue-green-deployment-how-to-ship"
gmail_thread: "1a25d2783e17a24a"
---

## Summary

A short interview-oriented explainer on blue-green deployment: run two identical production environments, deploy to the idle one, test it, then flip the load balancer. It walks through the cutover steps, the instant-rollback benefit, and the hidden costs, especially database schema compatibility, and compares it with rolling and canary deploys.

## Key takeaways

- Deploy to Green, run health checks and smoke tests on an internal address, then switch all traffic at the load balancer.
- Use connection draining so in-flight requests on Blue finish, and keep sessions in a shared store (e.g. Redis) so users stay logged in.
- Rollback is a load-balancer flip back to Blue, taking seconds instead of a redeploy.
- Both colours usually share one database, so schema changes must use expand and contract: add new column and dual-write, switch reads, then drop the old column in a later release.
- Rolling deploys are cheaper but mix versions and roll back slowly; canary limits blast radius; many teams combine blue-green environments with canary traffic shifting.

## Links

- [Blue-Green Deployment: How to Ship With Zero Downtime](https://betterengineers.substack.com/p/blue-green-deployment-how-to-ship) — The post itself, which has no outbound references. It explains running two identical production environments, deploying and testing on the idle one, then switching the load balancer, and it covers instant rollback, doubled infrastructure cost, backward-compatible schema changes and how the approach compares with rolling and canary deploys.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store named as the shared session store, so user sessions survive the switch between the blue and green environments. · area: databases-orms

## Worth learning next

- Blue-green and canary with Kubernetes (Argo Rollouts) or AWS (CodeDeploy, ALB weighted target groups).
- Expand-contract migrations for Postgres in a Node.js service.

## Source

- Issue on the web: https://betterengineers.substack.com/p/blue-green-deployment-how-to-ship
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25d2783e17a24a)
