---
title: "Week 20 : External System Integration"
source: "System Design Course from Systemdr"
date: 2026-12-05
topic: devops-observability
tags: [alerting, webhooks, incident-management, prometheus]
link: "https://sdcourse.substack.com/p/week-20-external-system-integration"
---

## Summary

A week of a hands-on course building a log platform, focused on the integration layer where events leave the system: Slack alerts, email, PagerDuty/OpsGenie routing, auto-created JIRA/ServiceNow tickets, filtered webhooks with retry, partitioned S3 export and Prometheus/Datadog metrics. The email covers the design concepts and architecture; the implementation is for paid readers.

## Key takeaways

- Alert fan-out: one CRITICAL event may page on-call, open a ticket and post to Slack; config-driven routing rules decide channels by severity and audience.
- Treat webhooks as contracts: template the JSON payload once so receivers validate fields instead of parsing free text; add dedup, rate limiting and retries.
- On-call routing is policy: PagerDuty Events API v2 uses `routing_key` and `dedup_key`; OpsGenie uses team escalation.
- Auto-ticket only on ERROR/CRITICAL and dedup by service + severity, or ticketing systems flood.
- Export logs to S3 partitioned by date and service so audits fetch one slice without full scans; lifecycle policies move old data to Glacier.
- Expose platform metrics via Prometheus `/metrics` or Datadog intake so external dashboards don't read raw logs.

## Worth learning next

- Building an alert router in Node.js with dedup keys and per-channel retry/backoff.
- S3 partitioning and lifecycle rules for log retention on AWS.
