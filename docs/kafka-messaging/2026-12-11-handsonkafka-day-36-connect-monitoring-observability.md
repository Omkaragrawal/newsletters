---
title: "Day 36: Connect Monitoring & Observability"
source: "Hands On Kafka"
date: 2026-12-11
topic: kafka-messaging
tags: [kafka-connect, observability, prometheus, jmx]
link: "https://handsonkafka.substack.com/p/day-36-connect-monitoring-and-observability-2d8"
gmail_thread: "1a2635e627885960"
---

## Summary

Day 36 of the Kafka Mastery (StreamSocial, Java and Spring Boot) course, in Module 4 on data integration and Kafka Connect. The lesson bridges the Connect workers' own JMX metrics into Prometheus on the monitoring stack set up earlier, and promises to separate what is verified from what is assumed. Only the goals are readable; the lesson body is for paid subscribers.

## Key takeaways

- Kafka Connect workers already expose their health through JVM JMX metrics; the job is to bridge those into Prometheus rather than invent new instrumentation.
- Wire monitoring onto the infrastructure that already exists (the Prometheus and Grafana stack from earlier lessons) instead of a parallel stack.
- Be explicit about which observability claims were actually verified against a running system and which are reasonable assumptions.

## Links

- [Day 36: Connect Monitoring & Observability](https://handsonkafka.substack.com/p/day-36-connect-monitoring-and-observability-2d8) — The lesson itself; the free part lists only the goals, and the exporter setup, metrics and code are behind the paywall. (not read: paywall)
- [Kafka Mastery: Building StreamSocial (series page)](https://handsonkafka.substack.com/s/kafka-mastery-building-streamsocial/) — Index of the course's daily lessons. (not read: from issue text)

## Packages and tools

- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — The integration framework whose worker metrics are being monitored · area: messaging-queues
- [Prometheus](https://prometheus.io) — Metrics store the JMX metrics are bridged into · area: observability
- [JMX Exporter](https://github.com/prometheus/jmx_exporter) — Common bridge that exposes JVM JMX metrics in Prometheus format · area: observability

## Worth learning next

- Which Kafka Connect metrics to alert on (task state and failures, source poll rate, sink offset commit errors, sink consumer lag), from the Connect monitoring docs.
- Running the JMX exporter as a Java agent in a container and scraping it from Prometheus.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-36-connect-monitoring-and-observability-2d8
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2635e627885960)
