---
title: "Design a Metrics Monitoring System (Datadog) — Walkthrough"
source: "System Design Roadmap"
date: 2026-09-22
topic: system-design
tags: [time-series, monitoring, system-design-interview, downsampling, capacity-planning]
link: "https://systemdr.systemdrd.com/p/design-a-metrics-monitoring-system"
gmail_thread: "1a0c72b8c62269e0"
---

## Summary

An interview walkthrough for designing a Datadog-style metrics system (also asked at Google and Meta). It frames the core tension as write throughput (millions of points per second) against interactive range queries over months, then covers clarifying questions, back-of-envelope estimates and the data model. The email stops after the data model step; the rest of the walkthrough is for subscribers, so this is a free preview only.

## Key takeaways

- Writes want sequential append; long-range queries want pre-aggregation; the design has to serve both.
- Scope it first: metrics only, 1M metrics/s, dashboard queries over 24h under 2 s, threshold and anomaly alerts, and tiered retention (15 s for 24 h, 1 min for 30 days, 1 h for 2 years).
- Estimate: 1M/s x 8 bytes is 8 MB/s; at 15 s resolution that is about 5.8B points and about 46 GB per day raw, about 1.4 TB over 30 days.
- Identify a series by metric name plus tag set (for example `cpu.usage{host=web-01, region=us-east}`), keep metadata separate from `(metric_id, timestamp) -> value` points in a write-optimised TSDB or LSM tree.
- Keep raw, minute and hour rollup tables filled by background jobs and drop raw data after its retention window.

## Links

- [Design a Metrics Monitoring System (Datadog) — Walkthrough](https://systemdr.systemdrd.com/p/design-a-metrics-monitoring-system) — The walkthrough itself; the email covers steps 1-3 (not read: from issue text).

## Packages and tools

- [InfluxDB](https://www.influxdata.com/) — Time-series database suggested for the datapoint store · area: databases-orms
- [Prometheus](https://prometheus.io/) — Monitoring system whose TSDB is named as an option for storage · area: observability

## Worth learning next

- How Prometheus TSDB blocks, the head block and compaction handle high write rates.
- Tag cardinality limits and their cost in a metrics pipeline.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-a-metrics-monitoring-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c72b8c62269e0)
