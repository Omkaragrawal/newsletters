---
title: "How Kafka Actually Works"
source: "The Coding Gopher"
date: 2026-11-09
topic: kafka-messaging
tags: [kafka, partitioning, consumer-groups, replication]
link: "https://thecodinggopher.substack.com/p/how-kafka-actually-works"
---

## Summary
The post explains Kafka as a distributed append-only log rather than a message queue, which accounts for replay, multiple readers per record, and per-partition ordering. It walks through four ideas: the log with offsets, partitions chosen by key hash, consumer groups that split partitions, and leader/follower replication with in-sync replicas. It closes with why Kafka is fast and a simple rule for choosing between Kafka and a queue.

## Key takeaways
- Reading a record never deletes it; each consumer group keeps its own offset, so a new service can replay history within the retention window.
- The partition is picked by hash(key) % partitions, so ordering is guaranteed only within a partition; choose keys like user_id to keep related events ordered.
- In a consumer group each partition goes to at most one consumer, so consumers beyond the partition count sit idle.
- Rebalances resume from the last committed offset, so records processed but not committed are read again: consumers must be idempotent.
- With acks=all, a write is acknowledged only when all in-sync replicas have it, and a caught-up follower is promoted if the leader dies.
- Speed comes from sequential disk writes, the OS page cache, zero-copy sendfile, and batched, compressed producer sends.
- Use a queue for one-off tasks for a single worker; use Kafka for events many systems need or for replay and backfills.

## Worth learning next
- In a Node.js consumer (kafkajs), practice manual offset commits after processing and make the handler idempotent with a processed-event key.
- Measure consumer lag and watch a rebalance happen when you scale a consumer deployment on Kubernetes.
