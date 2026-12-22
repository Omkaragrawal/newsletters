---
title: "Week 15: Advanced Operational Features"
source: "System Design Course from Systemdr"
date: 2026-09-26
topic: devops-observability
tags: [control-plane, blue-green, autoscaling, feature-flags, backups]
link: "https://sdcourse.substack.com/p/week-15-advanced-operational-features"
gmail_thread: "1a0dcffe07b204be"
---

## Summary

The week-15 capstone of the log-platform course: wiring seven operational modules (health monitoring, autoscaling, blue/green deploys, A/B testing, metrics collection, cost allocation, backup/recovery) into one "OpsForge" control plane, a FastAPI service with a React dashboard fed over WebSocket. It frames the split between the data plane that moves log bytes and the control plane that keeps it alive. Free preview only: the email ends after the architecture overview.

## Key takeaways

- Separate data plane (collectors, processors, storage) from control plane (watching, scaling, deploying, billing, protecting); platforms go dark when nobody watches the control plane.
- Health probes are contracts: if `/health` fails, traffic must not route there.
- Scale on service signals (logs/sec, queue depth), not guesses; it is the same loop as Kubernetes HPA with a different SLI.
- Blue/green: deploy to the standby slot, health-check, switch atomically, keep rollback; feature flags with hash bucketing decouple release from deploy (for example 10% rollout of a new parser).
- Metric cardinality costs money: aggregate in rolling buffers rather than exporting every event as a metric; tenant cost tags enable chargeback; backup frequency sets your RPO.
- The control loop runs every five seconds: simulate, ingest metrics, health check, evaluate scaling, record cost, optionally back up, broadcast.

## Links

- [Week 15: Advanced Operational Features](https://sdcourse.substack.com/p/week-15-advanced-operational-features) — The lesson itself (paywalled after the architecture section).

## Packages and tools

- [FastAPI](https://fastapi.tiangolo.com/) — Python web framework hosting the control plane. · area: web-frameworks
- [Velero](https://velero.io/) — Kubernetes backup tool cited as the production equivalent of the backup module. · area: devops-infra

## Worth learning next

- Kubernetes HPA with custom metrics (queue depth) via KEDA for Node.js workers.
- Blue/green vs canary deploys and how to automate rollback on health checks.

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-15-advanced-operational-features
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0dcffe07b204be)
