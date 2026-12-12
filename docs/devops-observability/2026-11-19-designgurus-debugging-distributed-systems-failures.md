---
title: "10 Distributed Systems Failures: Symptoms, Debugging Steps, and Fixes"
source: "System Design Nuggets"
date: 2026-11-19
topic: devops-observability
tags: [incident-response, debugging, observability, retries, sre]
link: "https://designgurus.substack.com/p/how-senior-engineers-debug-distributed"
gmail_thread: "1a1f37146a0400ca"
---

## Summary

Describes how senior engineers debug distributed incidents: mitigate before finding the root cause, scope the impact before theorising, write hypotheses with checkable predictions, and combine request views (traces) with resource views (saturation). It lists the observability toolkit needed in advance and works through failure scenarios as stories; the emailed portion covers the retry storm in full and starts the gray-failure case.

## Key takeaways

- Order of priorities: stop customer impact, then find the cause, then prevent recurrence; roll back a recent deploy rather than prove it guilty.
- Start with scope (who, what, when exactly, what changed); a unified change log overlaid on dashboards explains most incidents.
- Use the four golden signals per service and USE (utilisation, saturation, errors) per resource; saturation, such as a full connection pool, is the most-missed signal.
- Chart p50/p95/p99 broken down by instance, shard, tenant and version; averages hide a single bad instance (gray failure).
- Retry storm: independent, immediate retries at three layers turned a 90-second DB failover into a metastable outage; detect by comparing request rates between tiers.
- Fix with retries owned by one layer, exponential backoff with full jitter, a retry budget (~10%), propagated deadlines, load shedding, and failover game days.

## Links

- [10 Distributed Systems Failures: Symptoms, Debugging Steps, and Fixes](https://designgurus.substack.com/p/how-senior-engineers-debug-distributed) — The post itself. The free part covers the debugging mindset, the observability toolkit, the retry storm scenario and the first step of the gray-failure case; the rest is for paid subscribers, and the post cites no outside sources.

## Packages and tools

- [Kubernetes](https://kubernetes.io/) — Container orchestration platform; its events and node conditions are listed as part of the platform-health view during an incident · area: devops-infra

## Worth learning next

- Retry budgets and deadline propagation in Node.js HTTP clients (AbortSignal timeouts).
- Tail-based sampling with OpenTelemetry to keep slow and failed traces.

## Source

- Issue on the web: https://designgurus.substack.com/p/how-senior-engineers-debug-distributed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f37146a0400ca)
