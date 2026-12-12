---
title: "Day 31: Kafka Connect Architecture"
source: "Hands On Kafka"
date: 2026-11-24
topic: kafka-messaging
tags: [kafka, kafka-connect, rebalancing, docker-compose]
link: "https://handsonkafka.substack.com/p/day-31-kafka-connect-architecture-117"
gmail_thread: "1a20bd238b26b3d3"
---

## Summary

The opening lesson of a Kafka Connect module: it sets up a two-worker distributed-mode Connect cluster in Docker Compose, deploys three file source connectors, and proves rebalancing by starting with one worker and watching tasks move when the second joins. Custom connector code is deferred to the next lesson.

## Key takeaways

- Workers are JVM processes, connectors are logical configurations submitted over REST, and tasks are the units of work a connector is split into; FileStreamSourceConnector only ever creates one task, so three connectors are needed to get three spreadable tasks.
- Workers become one distributed cluster by sharing `CONNECT_GROUP_ID`, coordinating through Kafka like a consumer group.
- Connect stores state in three internal topics (configs, offsets, status) that it creates explicitly via AdminClient, even when broker auto topic creation is disabled.
- Prove rebalancing with a real state change (stop a worker, deploy, restart it, watch tasks move via the REST API) rather than a static snapshot.
- The assignor does not guarantee a perfectly even split (four tasks on two workers is not always 2/2), so do not assert exact distributions in tests.

## Links

- [Day 31 StreamSocial source code](https://github.com/sysdr/streamsocial-java-p/tree/main/day31-v2-streamsocial-source) — The lesson's companion project, with the two-worker Connect cluster in Docker Compose, the three file source connectors and the rebalance demo scripts. (not read: failed)
- [Day 31 working demo video](https://www.youtube.com/watch?v=j2ta1GR766Q) — A recorded run of tasks moving between Connect workers when one is stopped and restarted. (not read: failed)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Kafka's integration framework of workers, connectors and tasks, managed through a REST API and run here in distributed mode. · area: messaging-queues
- [FileStreamSourceConnector](https://kafka.apache.org/documentation/#connect) — Simple file source connector bundled with Kafka Connect that only ever creates one task. · area: messaging-queues
- [Kafka AdminClient](https://kafka.apache.org/documentation/#adminapi) — Admin API used to create Connect's internal config, offset and status topics explicitly. · area: messaging-queues
- [Kafka CLI tools](https://kafka.apache.org/documentation/#basic_ops) — `kafka-console-consumer` is used to check the records the connectors produce. · area: cli-terminal
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the StreamSocial services run on. · area: web-frameworks
- [Apache Maven](https://maven.apache.org) — Java build tool; the lesson builds and runs modules with `mvn`. · area: build-tooling
- [Exec Maven Plugin](https://www.mojohaus.org/exec-maven-plugin/) — Maven plugin (3.3.0) used to run helper classes. · area: build-tooling
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra
- [Docker Compose](https://docs.docker.com/compose/) — Multi-container definitions used to start the local lab environment. · area: devops-infra
- [jq](https://jqlang.org) — Command-line JSON processor used to read Connect REST API responses. · area: cli-terminal
- [Homebrew](https://brew.sh) — macOS package manager suggested for installing jq. · area: cli-terminal
- [APT](https://wiki.debian.org/Apt) — Debian and Ubuntu package manager, the Linux route for installing jq. · area: cli-terminal

## Worth learning next

- Writing a custom SourceConnector/SourceTask with proper offset tracking.
- Kafka Connect for CDC (Debezium) into a Node.js event pipeline.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-31-kafka-connect-architecture-117
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20bd238b26b3d3)
