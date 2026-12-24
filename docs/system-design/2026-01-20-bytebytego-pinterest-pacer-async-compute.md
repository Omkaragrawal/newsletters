---
title: "How Pinterest Built An Async Compute Platform for Billions of Task Executions"
source: "ByteByteGo"
date: 2026-01-20
topic: system-design
tags: [background-jobs, job-queues, sharding, zookeeper, bulkhead, case-study]
link: "https://blog.bytebytego.com/p/how-pinterest-built-an-async-compute"
gmail_thread: "19bdc43502ac8b47"
---

## Summary

A case study of how Pinterest replaced its job queue platform Pinlater with Pacer. Pinlater (a stateless Thrift front end, a sharded MySQL-style store and shared worker pools) handled billions of jobs a day but hit database lock contention, noisy-neighbour failures between queues, enqueue and dequeue competing for the same servers, and wasteful partitioning. Pacer adds a stateful dequeue broker that owns each queue partition exclusively (assigned by Apache Helix over ZooKeeper) and serves jobs from memory, sizes partitions per queue, runs each queue's workers in its own Kubernetes pods, and keeps the Thrift service for enqueue only.

## Key takeaways

- Many readers scanning every shard for ready jobs causes lock contention that grows as you add servers; give each partition exactly one owner (a broker) and the contention disappears.
- A broker that prefetches jobs into in-memory thread-safe buffers dropped dequeue latency to under 1 ms; cache in the component that serves the consumers, not in the database or front end.
- Size partitions to the queue: Pinlater gave every queue a partition in every shard, so over 50% of queries returned nothing; adaptive sharding brought empty results to near zero.
- One-partition queues give you strict FIFO ordering, which cross-shard parallel dequeue cannot.
- Separate the critical path from the background path: enqueue is user-facing and must not fail, dequeue can lag, so they should not share servers.
- Per-queue worker pods (CPU-heavy image work vs high-concurrency notifications) stop one queue's crash or load from affecting others and make tuning possible.
- Stateful services are fine when ownership and failover are managed (Helix detects broker failure and reassigns partitions).

## Links

- [Pacer: Pinterest's New Generation of Asynchronous Computing Platform](https://medium.com/pinterest-engineering/pacer-pinterests-new-generation-of-asynchronous-computing-platform-5c338a15d2a0) — Pinterest's own write-up of Pacer: dequeue brokers with Helix-managed partition ownership, adaptive partitioning and Kubernetes-based isolated workers. (not read: fetch limit)
- [PinLater: An asynchronous job execution system](https://medium.com/@Pinterest_Engineering/pinlater-an-asynchronous-job-execution-system-b8664cb8aa7d) — The original open-sourcing post for Pinlater, the system Pacer replaced. (not read: fetch limit)

## Packages and tools

- [Apache Helix](https://github.com/apache/helix) — Cluster management framework that assigns partitions to nodes and rebalances on failure. · area: devops-infra
- [Apache ZooKeeper](https://github.com/apache/zookeeper) — Coordination service storing partition configuration and assignments. · area: devops-infra
- [PinLater](https://github.com/pinterest/pinlater) — Pinterest's original open-source async job execution system. · area: messaging-queues
- [Apache Thrift](https://github.com/apache/thrift) — RPC framework used for the job submission service. · area: http-networking

## Worth learning next

- Partition ownership with leases (Helix, or a Kafka consumer group's partition assignment) as a general fix for contention.
- Postgres-backed job queues (SKIP LOCKED) and when they hit the same contention limits.
- Bulkhead isolation for Node.js background workers (separate deployments per queue in Kubernetes).

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-pinterest-built-an-async-compute
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdc43502ac8b47)
