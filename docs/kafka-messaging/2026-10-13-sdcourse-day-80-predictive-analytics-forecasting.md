---
title: "Day 80: Predictive Analytics for Forecasting"
source: "System Design Course"
date: 2026-10-13
topic: kafka-messaging
tags: [kafka-streams, monitoring, alerting, redis, postgres]
link: "https://sdcourse.substack.com/p/day-80-predictive-analytics-for-forecasting"
gmail_thread: "1a1347e633a5506a"
---

## Summary

Day 80 of a hands-on log-processing course builds a forecasting service that predicts log volume, error rate and latency per behaviour cluster and raises early-warning events before an SLO is breached. It runs Holt-Winters exponential smoothing incrementally inside a Kafka Streams topology, persists forecasts with confidence intervals to PostgreSQL, caches the next-window forecast in Redis, and serves them through an API gateway with circuit breakers.

## Key takeaways

- Incremental, stateful stream forecasting beats a nightly batch retrain for operations: the batch model is more accurate per run but arrives hours stale. Incremental models drift, so add periodic re-seeding.
- Holt-Winters (level, trend, seasonality) covers most log-volume/error-rate signal without a model registry, GPUs or train/serve skew; it can't model multi-variable causes.
- Key the state store by cluster ID so each workload keeps its own baseline and seasonality (the same "shard by tenant" idea as multi-tenant metrics).
- Alert on the confidence band, not the point estimate: fire only when the lower bound of the interval crosses the SLO, with a cooldown to avoid alert storms.
- Write forecasts to Postgres with JDBC batch inserts for durability, and write the hot next-window value to Redis with a TTL matching the forecast horizon; put a circuit breaker on Redis with Postgres fallback.
- Run forecasting in its own consumer group so a slow model or DB write never back-pressures raw ingestion; keep state in RocksDB at 30K+ events/sec; a 30-second punctuation kept DB writes under ~500 rows/sec; send unpersistable results to a dead-letter topic.

## Links

- [sdc-java-p: day80-predictive-analytics (GitHub)](https://github.com/sysdr/sdc-java-p/tree/main/day80/day80-predictive-analytics) — The course's source folder for this lesson, with the log-predictor forecasting service, the Postgres and Redis sinks and the API gateway described in the post. (not read: failed)

## Packages and tools

- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Hosts the forecasting topology: a custom processor keeps per-cluster Holt-Winters state in a key-value store and a 30-second wall-clock punctuation flushes forecasts. · area: messaging-queues
- [RocksDB](https://rocksdb.org/) — Embedded store that must back the Kafka Streams state at 30K+ events/sec instead of in-memory state. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Durable forecast store with confidence intervals, written with JDBC batch inserts. · area: databases-orms
- [Redis](https://redis.io/) — Hot cache for the next-window forecast per cluster, set with a TTL matching the forecast horizon. · area: databases-orms
- [Resilience4j](https://github.com/resilience4j/resilience4j) — Circuit breakers around the Redis reads in the API gateway, with PostgreSQL as the fallback. · area: http-networking
- [Micrometer](https://micrometer.io/) — Timers on every hop so p50, p95 and p99 latency show up without custom instrumentation. · area: observability
- [Grafana](https://grafana.com/) — Dashboards that display the Micrometer latency metrics. · area: observability
- [Prophet](https://github.com/facebook/prophet) — Forecasting library named as the heavier alternative the lesson deliberately avoids in favour of Holt-Winters. · area: ai-llm

## Worth learning next

- Kafka Streams state stores and punctuators, and the equivalent patterns in Node.js stream processors.
- Anomaly detection and forecast-based alerting (prediction intervals, drift detection) for backend SLOs.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-80-predictive-analytics-for-forecasting
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1347e633a5506a)
