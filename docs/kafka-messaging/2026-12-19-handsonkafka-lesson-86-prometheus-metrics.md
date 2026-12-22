---
title: "Lesson 86: Prometheus Metrics"
source: "Hands On Kafka"
date: 2026-12-19
topic: kafka-messaging
tags: [prometheus, metrics, consumer-lag, monitoring, kafka]
link: "https://handsonkafka.substack.com/p/lesson-86-prometheus-metrics"
gmail_thread: "1a28c913870b8e47"
---

## Summary

The lesson in the Uber-Lite course series on exposing Kafka consumer metrics to Prometheus. The free part covers three naive habits that fail silently: using high-cardinality labels like driver IDs or geo cells for drill-down, trusting the client's own lag metric, and computing lag inside a gauge callback on the scrape thread. The architecture section that follows is behind the paywall. Paid post: only the free preview is covered.

## Key takeaways

- Never put unbounded IDs in metric labels: every distinct label value is a separate in-memory time series, so 3,000 drivers x 5 metrics is 15,000 series that keep growing with churn, and tagging by H3 resolution-5 cell (about two million worldwide) could reach ten million series and tens of gigabytes, with no error until Prometheus slows and dies mid-incident.
- Kafka's client-side `records-lag-max` only updates when fetch responses arrive: a hung poll thread leaves a flat, healthy-looking 0, and a dead process makes the series vanish, so an alert like `lag > 1000` reads "no data" as "no problem". Measure lag from outside the consumer and alert on absent data too.
- Don't compute lag inside a gauge callback: the scrape thread calling into a non-thread-safe `KafkaConsumer` mid-`poll()` can throw `ConcurrentModificationException`, and `endOffsets` is a blocking broker round trip that stalls the scrape when the broker is slow.

## Links

- [Lesson 86: Prometheus Metrics](https://handsonkafka.substack.com/p/lesson-86-prometheus-metrics) — The lesson itself; the email holds only the naive-approach section before the paywall. (not read: from issue text)

## Packages and tools

- [Prometheus](https://prometheus.io/) — Pull-based metrics system whose per-series memory cost is the cardinality trap described. · area: observability
- [Micrometer](https://micrometer.io/) — JVM metrics facade; its `Gauge.builder` is used in the naive lag-gauge example. · area: observability
- [H3](https://h3geo.org/) — Hexagonal geospatial index; its cells are the example of a label that explodes cardinality. · area: utilities

## Worth learning next

- Track Kafka consumer lag from outside the app (Burrow, kafka-exporter or a lag-exporter) and add `absent()` alerts in Prometheus so a dead consumer pages instead of going quiet.
- Metric cardinality budgeting with prom-client in Node.js: bounded label sets, and exemplars or traces for per-entity drill-down.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-86-prometheus-metrics
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28c913870b8e47)
