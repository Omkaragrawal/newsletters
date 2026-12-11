---
title: "Day 80: Predictive Analytics for Forecasting"
source: "System Design Course"
date: 2026-10-13
topic: kafka-messaging
tags: [kafka-streams, monitoring, alerting, redis, postgres]
link: "https://sdcourse.substack.com/p/day-80-predictive-analytics-for-forecasting"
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

## Worth learning next

- Kafka Streams state stores and punctuators, and the equivalent patterns in Node.js stream processors.
- Anomaly detection and forecast-based alerting (prediction intervals, drift detection) for backend SLOs.
