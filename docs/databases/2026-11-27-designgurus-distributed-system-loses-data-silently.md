---
title: "10 Reasons Your Distributed System Loses Data Without Throwing an Error"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-27
topic: databases
tags: [durability, replication, kafka, outbox-pattern, concurrency, data-loss]
link: "https://designgurus.substack.com/p/10-reasons-your-distributed-system"
---

## Summary

A long guide to silent data loss: acknowledged writes that later vanish with no error, no alert and often no way to recover. The root idea is the gap between when a system acknowledges a write and when it is truly durable on enough independent machines. It walks through ten mechanisms with a story, why nothing alerts, detection and defenses for each, then a detection toolkit and an interview framework.

## Key takeaways

- Async replication plus failover loses the replication-lag window of committed writes; use semi-sync/consensus for data of record, cap allowed lag, and promote the most advanced replica.
- Durability settings (fsync policy, write caches, broker acks, Redis AOF interval, write-behind caches) are often latency choices made long ago; crash-test with sequence-numbered records.
- Quorums: R + W > N (e.g. N=3, W=R=2); W=1 is only as durable as one node; hinted handoff is not a durability guarantee.
- Last-write-wins with clock skew silently discards newer writes; prefer version vectors, CRDTs, hybrid logical clocks or a single writer per key. Use fencing tokens and majority quorums against split brain.
- Kafka/queues: commit offsets after processing (disable blind auto-commit), make consumers idempotent, producers acks=all with min.insync.replicas > 1 and idempotence, alert on DLQ entries, and alert on consumer lag measured in time against retention.
- Dual writes (DB then publish) diverge on crashes; use the transactional outbox or CDC.
- Application code drops data via swallowed exceptions, fire-and-forget calls, bounded buffers and timeouts treated as failures (they are unknown outcomes); lost updates come from read-modify-write, fixed with atomic/conditional updates or optimistic locking.
- Detection must be built: end-to-end counters and sequence numbers, reconciliation jobs, canary writes, crash testing, checksums, and restore-tested backups.

## Worth learning next

- Transactional outbox with PostgreSQL and a relay to Kafka (or Debezium CDC) for a Node.js service.
- KafkaJS producer/consumer durability settings: acks, idempotent producer, manual offset commits.
- Optimistic concurrency with version columns and atomic UPDATE ... SET qty = qty - 1 WHERE qty >= 1.
