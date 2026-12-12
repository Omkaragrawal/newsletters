---
title: "Week 12: Advanced Analytics"
source: "sdcourse (System Design Course with Java)"
date: 2026-11-14
topic: devops-observability
tags: [logging, anomaly-detection, root-cause-analysis, kafka, alerting]
link: "https://sdcourse.substack.com/p/week-12-advanced-analytics"
gmail_thread: "1a1d8d10af1cfd08"
---

## Summary

A course lesson that builds a streaming log analytics service running seven passes over every ingested log line: template mining, severity classification, online clustering, rate forecasting, correlation, root-cause ranking and fix recommendations. It runs locally in memory or in a distributed profile with Kafka, PostgreSQL, Redis and Prometheus, and argues the hard part is keeping these stages coherent under streaming order and shared state while avoiding alert fatigue.

## Key takeaways

- Mine structure first: the Drain algorithm builds a fixed-depth parse tree for O(depth) template lookup, after masking IPs and UUIDs so templates capture shape, not parameters.
- Without masking and templating, clustering invents a new "pattern" for every request id.
- Online clustering seeds a new cluster only when distance exceeds a threshold and periodically merges near-duplicate centroids.
- Forecast rates, not messages: Holt-Winters per series, alerting when the lower prediction band crosses the threshold rather than on a point spike, which reduces false pages.
- Correlate errors with PMI over short windows and streaming Pearson, keep only lag-consistent edges, and use random walk with restart on the causal graph to surface upstream causes.
- Rank known fixes by similarity, feedback confidence and recency decay so obsolete runbooks stop resurfacing.

## Links

- [Week 12: Advanced Analytics](https://sdcourse.substack.com/p/week-12-advanced-analytics) — The lesson itself, which has no outbound links; the free preview describes a Spring Boot service running seven analytics stages per log line, from Drain template mining through Holt-Winters forecasting to random-walk root cause, and the rest is for paid subscribers.

## Packages and tools

- [Spring Boot](https://spring.io/projects/spring-boot) — Java framework for the single analytics service · area: web-frameworks
- [H2](https://www.h2database.com) — In-memory Java SQL database used in the local profile · area: databases-orms
- [Apache Kafka](https://kafka.apache.org) — Event transport swapped in by the distributed profile · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org) — Durable store in the distributed profile · area: databases-orms
- [Redis](https://redis.io) — Shared state in the distributed profile · area: databases-orms
- [Prometheus](https://prometheus.io) — Scrapes the service's counters, which should stay non-zero under synthetic traffic · area: observability
- [JGraphT](https://jgrapht.org) — Java graph library that holds the causal graph for the random-walk root-cause step · area: utilities

## Worth learning next

- Log template mining (Drain) for structured logging pipelines from Node.js services.
- Forecast-based alerting in Prometheus/Grafana instead of static thresholds.
- Building a log ingestion pipeline on Kafka with consumer groups per analytics stage.

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-12-advanced-analytics
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d8d10af1cfd08)
