---
title: "100 System Design Terms You Should Be Able to Explain in an Interview"
source: "System Design Nuggets"
date: 2026-11-01
topic: system-design
tags: [system-design-interview, distributed-systems, consistency, databases, reliability]
link: "https://designgurus.substack.com/p/the-system-design-glossary-100-terms"
---

## Summary

A glossary of 100 system design terms grouped into core infrastructure, data and storage, distributed systems, and advanced concepts, each defined by its mechanism and the trade-off it introduces. The argument is that precise vocabulary (linearizability, LSM tree, fan-out on read) signals real understanding in interviews. It closes with ways to use the list: check you can define each term, give an example and name its trade-off.

## Key takeaways

- Availability numbers to remember: 99.9% is about 8.7 hours of downtime per year, 99.99% about 52 minutes; error budget is the inverse of the SLO.
- Pairs worth knowing as contrasts: ACID vs BASE, OLTP vs OLAP (row vs columnar), normalization vs denormalization, B-tree (read-friendly) vs LSM tree (write-optimized, compaction cost), at-least-once vs at-most-once vs "exactly-once" (really at-least-once + idempotent consumers).
- Quorum: with N nodes, majority is N/2 + 1; read and write quorums that overlap guarantee a read sees the latest write; five nodes tolerate two failures.
- Fencing tokens (monotonic numbers checked by the resource) stop a paused, stale lock or leader from corrupting state after its lease expires.
- Reliability patterns to name precisely: circuit breaker states (closed, open, half-open), bulkheads (separate pools per dependency), backpressure via bounded queues, DLQ depth as an alert metric.
- Data-movement patterns: outbox (business row + event row in one transaction, relay publishes) and CDC from the WAL (Debezium) for keeping search indexes and services in sync.
- Advanced terms (CRDT vs OT, Merkle-tree anti-entropy, hinted handoff, read repair, consistent core like etcd/ZooKeeper, cell-based architecture) are the differentiators at senior/staff level.

## Worth learning next

- Practise explaining outbox + CDC with Kafka for a Node.js service, including how consumers stay idempotent.
- Read how Cassandra/Dynamo-style systems combine hinted handoff, read repair and Merkle-tree anti-entropy.
