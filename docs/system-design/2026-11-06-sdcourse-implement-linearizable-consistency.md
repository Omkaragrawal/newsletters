---
title: "Day 188: Implement Linearizable Consistency"
source: "System Design Course"
date: 2026-11-06
topic: system-design
tags: [consistency, quorum, leader-election, leases, distributed-systems]
link: "https://sdcourse.substack.com/p/day-188-implement-linearizable-consistency"
---

## Summary

A hands-on lesson that adds linearizable consistency to a 5-node cluster: a leader assigns a gap-free sequence number to every write, writes commit only after a majority stores them durably, and reads use the read-index protocol so a partitioned old leader can never serve stale data. A concurrent-history checker verifies that real-time order and observed order never disagree. It also explains where linearizability is worth its cost in a log-processing system (metadata, locks, leases) and where eventual consistency is fine (raw log ingestion).

## Key takeaways

- Linearizability: if operation A completes before B starts in wall-clock time, B must see A's effect, and the system behaves as if there were one copy of the data.
- Quorum writes alone are not enough; a silently partitioned leader can keep answering reads from stale state.
- Read-index: before serving a read, the leader confirms it still has a majority via a heartbeat round; if it cannot, it refuses (503) rather than return a wrong answer.
- All three pieces are required: total ordering defines "latest", quorum commit prevents losing acknowledged writes, read-index prevents stale reads.
- Use the strong guarantee only where decisions depend on it (partition ownership, leader assignment, distributed locks, lease grants); keep high-volume ingestion eventually consistent.
- Lease-based reads (as in etcd's lease read mode) skip the per-read heartbeat while a leader lease is valid; set the lease well under the election timeout because it depends on loosely synchronised clocks.
- Followers redirect writes and refuse direct reads (HTTP 421 with a leader hint), and pre-vote keeps a healed node from forcing a disruptive election.

## Worth learning next

- How etcd (used by Kubernetes) implements ReadIndex vs lease-based reads.
- Kafka's KRaft controller quorum and how it keeps metadata strongly consistent.
