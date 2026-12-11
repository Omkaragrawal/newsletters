---
title: "Blue-Green Deployment: How to Ship With Zero Downtime"
source: "Better Engineering from Better Engineers"
date: 2026-12-10
topic: devops-observability
tags: [deployments, blue-green, zero-downtime, schema-migrations]
link: "https://betterengineers.substack.com/p/blue-green-deployment-how-to-ship"
---

## Summary

A short interview-oriented explainer on blue-green deployment: run two identical production environments, deploy to the idle one, test it, then flip the load balancer. It walks through the cutover steps, the instant-rollback benefit, and the hidden costs, especially database schema compatibility, and compares it with rolling and canary deploys.

## Key takeaways

- Deploy to Green, run health checks and smoke tests on an internal address, then switch all traffic at the load balancer.
- Use connection draining so in-flight requests on Blue finish, and keep sessions in a shared store (e.g. Redis) so users stay logged in.
- Rollback is a load-balancer flip back to Blue, taking seconds instead of a redeploy.
- Both colours usually share one database, so schema changes must use expand and contract: add new column and dual-write, switch reads, then drop the old column in a later release.
- Rolling deploys are cheaper but mix versions and roll back slowly; canary limits blast radius; many teams combine blue-green environments with canary traffic shifting.

## Worth learning next

- Blue-green and canary with Kubernetes (Argo Rollouts) or AWS (CodeDeploy, ALB weighted target groups).
- Expand-contract migrations for Postgres in a Node.js service.
