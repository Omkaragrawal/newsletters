---
title: "Week 9: Observability & Monitoring (Days 41–45)"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-09-23
topic: devops-observability
tags: [observability, metrics-cardinality, prometheus, structured-logging, job-scheduling]
link: "https://javatsc.substack.com/p/week-9-observability-and-monitoring"
gmail_thread: "1a0cc1a8566a1ef2"
---

## Summary

Week 9 of a hands-on Java/Spring Boot system design course: build an observable task scheduler where every run produces a durable state change, a structured event and a metric. The stack is Spring Boot 4.1, Java 21 virtual threads, PostgreSQL 18, Prometheus, Alertmanager, Loki, Grafana Alloy and Grafana. Free preview only: the email covers the goal and architecture, then cuts off before the build steps.

## Key takeaways

- Separate an execution plane (scan persisted task definitions, advance `nextRunAt`, run work on virtual threads) from an evidence plane that observes without deciding whether work may run.
- Each signal answers a different question: the database says what happened to one execution, metrics say whether the failure rate is rising, logs give the context for a specific failure.
- Keep metric labels low-cardinality (an `outcome` label with three values); task and execution IDs belong in logs, because millions of IDs as labels create millions of time series and can exhaust Prometheus memory.
- Use the framework's built-in structured (JSON) logging shipped by an agent (Grafana Alloy replacing Promtail) rather than custom network appenders, so job execution never waits on a log server.

## Links

- [Week 9: Observability & Monitoring (Days 41–45)](https://javatsc.substack.com/p/week-9-observability-and-monitoring) — The lesson itself; the email stops after the architecture section (not read: from issue text).

## Packages and tools

- [Spring Boot](https://spring.io/projects/spring-boot) — Framework for the scheduler service, with built-in structured logging · area: web-frameworks
- [Prometheus](https://prometheus.io/) — Metrics store for run outcomes and rates · area: observability
- [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/) — Routes alerts from Prometheus rules · area: observability
- [Grafana Loki](https://grafana.com/oss/loki/) — Central store for JSON logs · area: observability
- [Grafana Alloy](https://grafana.com/oss/alloy-opentelemetry-collector/) — Telemetry agent that replaces Promtail for shipping logs · area: observability
- [Grafana](https://grafana.com/) — Dashboards over metrics and logs · area: observability
- [PostgreSQL](https://www.postgresql.org/) — Persists task definitions and execution history · area: databases-orms

## Worth learning next

- Audit the label cardinality of prom-client metrics in your Node.js services.
- Build a job runner where status lives in Postgres, rates in Prometheus and per-run context in structured logs (pino).

## Source

- Issue on the web: https://javatsc.substack.com/p/week-9-observability-and-monitoring
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0cc1a8566a1ef2)
