---
title: "Week 20 : External System Integration"
source: "System Design Course from Systemdr"
date: 2026-12-05
topic: devops-observability
tags: [alerting, webhooks, incident-management, prometheus]
link: "https://sdcourse.substack.com/p/week-20-external-system-integration"
gmail_thread: "1a244e7748cdca1c"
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

## Links

- [Week 20 : External System Integration](https://sdcourse.substack.com/p/week-20-external-system-integration) — The lesson itself, which has no outbound links; the free preview covers the architecture for alerting, on-call routing, ticketing, webhooks, S3 export and metrics, and the implementation is for paid subscribers.

## Packages and tools

- [Slack](https://slack.com) — Alert destination for routed events · area: utilities
- [PagerDuty](https://www.pagerduty.com) — On-call paging through the Events API v2 with routing and dedup keys · area: observability
- [Opsgenie](https://www.atlassian.com/software/opsgenie) — On-call routing with team escalation · area: observability
- [Jira](https://www.atlassian.com/software/jira) — Target for auto-created tickets on ERROR and CRITICAL events · area: utilities
- [ServiceNow](https://www.servicenow.com) — Alternative ticketing target · area: utilities
- [Grafana OnCall](https://github.com/grafana/oncall) — Open-source on-call management named as a routing target · area: observability
- [Datadog](https://www.datadoghq.com) — Metrics intake for external dashboards · area: observability
- [Prometheus](https://prometheus.io) — Scrapes the platform's /metrics endpoint · area: observability
- [MinIO](https://github.com/minio/minio) — S3-compatible object store for local export testing · area: databases-orms
- [Amazon S3](https://aws.amazon.com/s3/) — Destination for date- and service-partitioned log exports · area: devops-infra
- [Amazon S3 Glacier](https://aws.amazon.com/s3/storage-classes/glacier/) — Archive tier that lifecycle rules move old exports to · area: devops-infra
- [SQLite](https://www.sqlite.org) — Local store for the integration hub · area: databases-orms

## Worth learning next

- Building an alert router in Node.js with dedup keys and per-channel retry/backoff.
- S3 partitioning and lifecycle rules for log retention on AWS.

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-20-external-system-integration
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a244e7748cdca1c)
