---
title: "Day 20: Replication & ISR Management"
source: "Hands On Kafka"
date: 2026-10-16
topic: kafka-messaging
tags: [kafka, replication, durability, leader-election, fault-tolerance]
link: "https://handsonkafka.substack.com/p/day-20-replication-and-isr-management"
gmail_thread: "1a143d93ee386d25"
---

## Summary

The last lesson of the course's producer-reliability module runs a partition-leader failover demo on a local three-broker Kafka cluster and contrasts it with the earlier KRaft controller failover. It separates the metadata plane (the controller quorum that tracks topics, partitions and leaders) from the data plane (each partition's own leader serving reads and writes). It explains the in-sync replica set as a live list of replicas trusted for leader election, distinct from the fixed replication factor, and shows what `min.insync.replicas=2` protects against by killing one broker and then a second. It ends with a sketch of how this extends to multi-region disaster recovery with rack-aware placement and MirrorMaker 2.

## Key takeaways

- Controller failover and partition-leader failover are different mechanisms that happen to run on the same brokers; killing one does not necessarily affect the other.
- Replication factor is set at topic creation, while ISR membership shrinks and grows as replicas fall behind or recover.
- A new leader is chosen only from the ISR, never from a stale replica, so committed data is not silently lost.
- With replication factor 3 and `min.insync.replicas=2`, `acks=all` writes keep succeeding with one broker down and are rejected with two down, which is the intended durability line.
- A restarted broker rejoins the ISR only after it catches up on the data it missed.
- Multi-region DR needs a second cluster plus asynchronous cross-cluster replication such as MirrorMaker 2; ISR alone covers a single cluster.

## Links

- [Day 20 StreamSocial source code](https://github.com/sysdr/streamsocial-java-p/tree/main/day20-v2-streamsocial-source/streamsocial) — The lesson's companion project in the course repository, with the three-broker cluster setup and the partition-leader failover demo scripts the article runs. (not read: failed)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [KRaft](https://kafka.apache.org/documentation/#kraft) — Kafka's built-in Raft controller quorum that manages cluster metadata; its failover is contrasted with partition-leader failover. · area: messaging-queues
- [Kafka CLI tools](https://kafka.apache.org/documentation/#basic_ops) — Shell tools shipped with Kafka; `kafka-topics --describe` shows each partition's leader and ISR during the demo. · area: cli-terminal
- [MirrorMaker 2](https://kafka.apache.org/documentation/#georeplication) — Kafka's cross-cluster replication tool, suggested for multi-region disaster recovery. · area: messaging-queues
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the StreamSocial services run on. · area: web-frameworks
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra
- [PostgreSQL](https://www.postgresql.org) — Relational database that is part of the StreamSocial lab stack. · area: databases-orms

## Worth learning next

- Reproduce the failover on a local Docker Compose Kafka cluster and watch `kafka-topics --describe` while producing with `acks=all` from a Node.js client such as KafkaJS.
- Read up on unclean leader election and rack-aware replica placement on Kubernetes with Strimzi.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-20-replication-and-isr-management
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a143d93ee386d25)
