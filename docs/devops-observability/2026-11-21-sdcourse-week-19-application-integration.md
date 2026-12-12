---
title: "Week 19 : Application Integration"
source: "System Design Course from Systemdr"
date: 2026-11-21
topic: devops-observability
tags: [observability, logging, tracing, feature-flags]
link: "https://sdcourse.substack.com/p/week-19-application-integration"
gmail_thread: "1a1fcdec1bfd3ba5"
---

## Summary

A lesson from a hands-on course building a log platform, focused on the application integration layer: SDK log ingestion, structured context, trace propagation, APM correlation, deploy markers, error fingerprinting and feature-flag audit logs. It explains how these pieces turn raw application logs into correlated, searchable context for answering "what broke and why" during an incident.

## Key takeaways

- Structured logs are a contract (`service_name`, `trace_id`, fields); breaking the shape makes downstream grouping fail silently.
- Propagate a trace ID header from gateway to downstream services so all logs join one request waterfall.
- Stamp every log with the deployed version and commit active at that time so error spikes can be tied to releases.
- Fingerprint errors by normalizing dynamic values (IDs, timestamps) and hashing the rest (e.g. SHA-256) to collapse noise into groups.
- Keep an immutable audit log of feature-flag evaluations and toggles as compliance and incident evidence.

## Links

- [Week 19 : Application Integration](https://sdcourse.substack.com/p/week-19-application-integration) — The lesson itself, which has no outbound links; the free preview covers the architecture of SDK ingest, trace propagation, deploy markers, error fingerprinting and flag audit logs, and the seven engine write-ups are for paid subscribers.

## Packages and tools

- [FastAPI](https://github.com/fastapi/fastapi) — Python framework for the integration platform's API · area: web-frameworks
- [SQLite](https://www.sqlite.org) — Store for logs, deploys and flag audit records · area: databases-orms
- [Sentry](https://sentry.io) — Cited as the model for release health and error grouping · area: observability
- [Datadog](https://www.datadoghq.com) — Cited as the model for joining logs to APM traces · area: observability
- [LaunchDarkly](https://launchdarkly.com) — Cited as the model for feature-flag evaluation logs · area: devops-infra

## Worth learning next

- OpenTelemetry trace context propagation in Node.js (Express/Fastify) services.
- Structured logging with pino and correlating logs with traces.

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-19-application-integration
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1fcdec1bfd3ba5)
