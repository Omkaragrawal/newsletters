---
title: "Inside Apache Kafka: How Partitions, Brokers, and Consumers Work Together"
source: "System Design Nuggets"
date: 2026-10-15
topic: kafka-messaging
tags: [kafka, partitioning, consumer-groups, system-design-interview, throughput]
link: "https://designgurus.substack.com/p/kafka-in-system-design-how-it-works"
---

## Summary

The post explains Kafka from its origin at LinkedIn, where point-to-point integrations between many data sources and consumers had become unmanageable and traditional queues deleted messages after acknowledgement. Kafka's answer was a durable, ordered, append-only log that any number of consumers can read and replay from their own offsets. It walks through how a partition is stored on disk as segment files with sparse offset indexes, why sequential I/O, the OS page cache and zero-copy `sendfile` make it fast, and how topics split into partitions that set the limit on parallelism. The email cuts off at the start of the producer write path, so replication, delivery semantics and scaling sections are not included here.

## Key takeaways

- Kafka is a log, not a queue: consumed messages stay until retention expires, so new consumers can read history and buggy consumers can reset offsets and reprocess.
- Each partition is a directory of segment files (log plus sparse index); the active segment rolls at a size or time limit and closed segments are immutable.
- Throughput comes from sequential appends and reads, OS read-ahead and page cache, and zero-copy transfer from page cache to socket.
- Ordering is guaranteed only within a partition; there is no ordering across partitions.
- Keyed records go to `hash(key) mod partitions`, giving per-key ordering as long as the partition count does not change; unkeyed records are spread for balance.
- Partition count caps consumer parallelism in a group: extra consumers beyond the partition count sit idle.
- Too few partitions limit throughput; too many waste file handles, memory and replication work, so size for expected peak consumer parallelism.

## Worth learning next

- In a Node.js service using KafkaJS or a librdkafka client, pick message keys deliberately (e.g. order ID) and observe partition assignment and ordering.
- Study what happens to key-to-partition mapping when you add partitions, and how to plan partition counts up front.
