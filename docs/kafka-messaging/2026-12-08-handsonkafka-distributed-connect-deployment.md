---
title: "Day 35: Distributed Connect Deployment"
source: "Hands On Kafka"
date: 2026-12-08
topic: kafka-messaging
tags: [kafka-connect, fault-tolerance, at-least-once, rebalancing]
link: "https://handsonkafka.substack.com/p/day-35-distributed-connect-deployment-68d"
gmail_thread: "1a253eb28cacd62a"
---

## Summary

A hands-on lesson proving Kafka Connect fault tolerance in distributed mode by hard-killing the worker that owns a running source task and checking it is reassigned and finishes without data loss. It stresses that a worker dying is different from a worker joining, explains how to make the failure reproducible, and defines "no data loss" precisely under at-least-once delivery.

## Key takeaways

- Use `docker kill`, not `docker stop`: an abrupt failure is what fault tolerance is about; a graceful stop is a cooperative rebalance.
- Connect workers use group-membership heartbeats like consumers; failure is only detected after the session timeout elapses, so demos should poll rather than assume fixed timings.
- To kill a task mid-stream reliably, add optional `max.records.per.poll` and `poll.delay.ms` configs that default to the old behaviour, and prove that with a test.
- "No data loss" here means every distinct record arrives at least once; a duplicate near the kill (read but offset not yet committed) is expected at-least-once behaviour.
- Verify with distinct IDs >= source count rather than an exact message count, which a harmless duplicate would fail.

## Links

- [StreamSocial Day 35 source code](https://github.com/sysdr/streamsocial-java-p/tree/main/day35-v2-streamsocial-source/streamsocial) — The course repository folder with the multi-worker Connect setup and the scripts that kill a worker and verify the results. (not read: failed)
- [Day 35 demo video](https://www.youtube.com/watch?v=cQ-lSfZhL4s) — A video walkthrough of killing the worker that owns a task and watching the task move to another worker. (not read: failed)

## Packages and tools

- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Run in distributed mode so that tasks are reassigned when a worker dies · area: messaging-queues
- [Apache Kafka](https://kafka.apache.org) — The broker that stores Connect's config, offset and status topics · area: messaging-queues
- [Spring Boot](https://spring.io/projects/spring-boot) — Framework used for the StreamSocial application · area: web-frameworks
- [Docker](https://www.docker.com) — Runs the Connect workers as containers so one can be hard-killed · area: devops-infra
- [Maven](https://maven.apache.org) — Builds the connector · area: build-tooling
- [curl](https://curl.se) — Queries the Connect REST API for connector and task status · area: cli-terminal
- [jq](https://jqlang.org) — Filters the JSON returned by the Connect REST API · area: cli-terminal
- [Prometheus](https://prometheus.io) — Scrapes the Connect worker metrics · area: observability
- [Grafana](https://grafana.com) — Dashboards for the worker and task metrics · area: observability
- [JMX Exporter](https://github.com/prometheus/jmx_exporter) — Exposes the workers' JMX metrics in Prometheus format · area: observability

## Worth learning next

- Kafka Connect offset commit intervals and exactly-once source connector support.
- Consumer group session timeout, heartbeat and rebalance protocol tuning (cooperative sticky assignor).

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-35-distributed-connect-deployment-68d
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a253eb28cacd62a)
