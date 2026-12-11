---
title: "12 Silent Failure Modes in Backend Systems"
source: "System Design Nuggets"
date: 2026-12-10
topic: devops-observability
tags: [monitoring, reliability, error-handling, reconciliation, alerting]
link: "https://designgurus.substack.com/p/12-silent-failure-modes-in-backend"
---

## Summary
A guide to failures that do the wrong thing without raising an error, so dashboards stay green while the damage builds up for weeks. It opens with a billing bug where rounding quietly cost 6% of revenue for a month. It explains why such failures go silent: monitoring counts events, success is measured at the protocol layer rather than the business layer, and resilience features hide the degradation. The fix it proposes is to monitor expected outcomes, then it works through failure modes such as swallowed errors and partial success reported as success.

## Key takeaways
- Error-based alerting can't see things that never happened: a job that didn't run, a dropped message, or a stalled consumer showing zero errors.
- An HTTP 200 or a committed transaction can still be a business failure (wrong value, missing notification), so track business-outcome metrics.
- Retries, fallbacks, caches and circuit breakers can hide degradation for months. Count how often fallback paths and retries fire.
- Swallowed errors: count handled errors as metrics, compare output rates against input rates (e.g. audit rows vs. actions), and lint for empty catch blocks and un-awaited promises.
- Partial success: parse per-item results from bulk APIs, reconcile sent/accepted/rejected counts, and send rejects to a monitored DLQ.
- General toolkit: heartbeats, freshness indicators, synthetic probes and scheduled source-to-destination reconciliation.

## Worth learning next
- Dead-man's-switch and heartbeat alerting for cron and batch jobs
- Data reconciliation jobs between services and data stores
- Unhandled promise rejections and floating promises in Node.js
