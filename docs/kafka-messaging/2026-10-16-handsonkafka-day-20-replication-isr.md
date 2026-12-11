---
title: "Day 20: Replication & ISR Management"
source: "Hands On Kafka"
date: 2026-10-16
topic: kafka-messaging
tags: [kafka, replication, durability, leader-election, fault-tolerance]
link: "https://handsonkafka.substack.com/p/day-20-replication-and-isr-management"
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

## Worth learning next

- Reproduce the failover on a local Docker Compose Kafka cluster and watch `kafka-topics --describe` while producing with `acks=all` from a Node.js client such as KafkaJS.
- Read up on unclean leader election and rack-aware replica placement on Kubernetes with Strimzi.
