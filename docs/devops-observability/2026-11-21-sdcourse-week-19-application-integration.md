---
title: "Week 19 : Application Integration"
source: "System Design Course from Systemdr"
date: 2026-11-21
topic: devops-observability
tags: [observability, logging, tracing, feature-flags]
link: "https://sdcourse.substack.com/p/week-19-application-integration"
---

## Summary

A lesson from a hands-on course building a log platform, focused on the application integration layer: SDK log ingestion, structured context, trace propagation, APM correlation, deploy markers, error fingerprinting and feature-flag audit logs. It explains how these pieces turn raw application logs into correlated, searchable context for answering "what broke and why" during an incident.

## Key takeaways

- Structured logs are a contract (`service_name`, `trace_id`, fields); breaking the shape makes downstream grouping fail silently.
- Propagate a trace ID header from gateway to downstream services so all logs join one request waterfall.
- Stamp every log with the deployed version and commit active at that time so error spikes can be tied to releases.
- Fingerprint errors by normalizing dynamic values (IDs, timestamps) and hashing the rest (e.g. SHA-256) to collapse noise into groups.
- Keep an immutable audit log of feature-flag evaluations and toggles as compliance and incident evidence.

## Worth learning next

- OpenTelemetry trace context propagation in Node.js (Express/Fastify) services.
- Structured logging with pino and correlating logs with traces.
