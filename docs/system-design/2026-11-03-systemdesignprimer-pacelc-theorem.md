---
title: "PACELC Theorem"
source: "System Design Primer"
date: 2026-11-03
topic: system-design
tags: [trade-offs, consistency, latency, replication, quorum]
link: "https://systemdesignprimer.substack.com/p/pacelc-theorem"
---

## Summary

Explains PACELC as the missing half of CAP: CAP covers the rare partition, while PACELC also covers normal operation, where every replicated write forces a choice between latency and consistency. The decision comes down to when a write is acknowledged, after the local copy or after remote replicas confirm. It shows how quorum settings turn this into a dial and places Dynamo-style and Spanner-style systems on it.

## Key takeaways

- PACELC: if Partition, choose Availability or Consistency; Else, choose Latency or Consistency.
- Cross-region round trips (about 60-80 ms across the US, 70-100 ms transatlantic, 150+ ms to Asia) set a floor on consistent write latency.
- EL: acknowledge after the local write; remote replicas catch up and reads may be stale. EC: wait for remote confirmations and pay at least one round trip.
- With N replicas, choosing R + W > N guarantees read and write sets overlap, so reads see a fresh copy (Cassandra-style tunable consistency).
- "Strongly consistent" is really a latency claim and "highly available" is a staleness claim; Dynamo-style stores default to EL, Spanner-style to EC.

## Worth learning next

- Cassandra/DynamoDB consistency levels and how they map to p99 latency in a multi-region AWS setup.
- How Kafka's acks and min.insync.replicas settings make the same latency vs durability trade-off.
