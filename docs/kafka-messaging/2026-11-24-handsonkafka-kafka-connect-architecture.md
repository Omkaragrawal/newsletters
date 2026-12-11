---
title: "Day 31: Kafka Connect Architecture"
source: "Hands On Kafka"
date: 2026-11-24
topic: kafka-messaging
tags: [kafka, kafka-connect, rebalancing, docker-compose]
link: "https://handsonkafka.substack.com/p/day-31-kafka-connect-architecture-117"
---

## Summary

The opening lesson of a Kafka Connect module: it sets up a two-worker distributed-mode Connect cluster in Docker Compose, deploys three file source connectors, and proves rebalancing by starting with one worker and watching tasks move when the second joins. Custom connector code is deferred to the next lesson.

## Key takeaways

- Workers are JVM processes, connectors are logical configurations submitted over REST, and tasks are the units of work a connector is split into; FileStreamSourceConnector only ever creates one task, so three connectors are needed to get three spreadable tasks.
- Workers become one distributed cluster by sharing `CONNECT_GROUP_ID`, coordinating through Kafka like a consumer group.
- Connect stores state in three internal topics (configs, offsets, status) that it creates explicitly via AdminClient, even when broker auto topic creation is disabled.
- Prove rebalancing with a real state change (stop a worker, deploy, restart it, watch tasks move via the REST API) rather than a static snapshot.
- The assignor does not guarantee a perfectly even split (four tasks on two workers is not always 2/2), so do not assert exact distributions in tests.

## Worth learning next

- Writing a custom SourceConnector/SourceTask with proper offset tracking.
- Kafka Connect for CDC (Debezium) into a Node.js event pipeline.
