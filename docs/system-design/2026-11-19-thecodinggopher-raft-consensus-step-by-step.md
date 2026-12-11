---
title: "How Raft Consensus Works, Step by Step"
source: "The Coding Gopher"
date: 2026-11-19
topic: system-design
tags: [raft, consensus, etcd, distributed-systems, leader-election]
link: "https://thecodinggopher.substack.com/p/raft-consensus-step-by-step"
---

## Summary

A clear step-by-step explanation of Raft: terms, leader election, log replication, the voting rule that makes it safe, and what it costs in production systems such as etcd (and therefore Kubernetes), Consul, CockroachDB and Kafka KRaft.

## Key takeaways

- One leader per term orders all writes; an entry is committed once a majority stores it. Use 3 or 5 nodes; 4 nodes still tolerate only one failure.
- Terms act as a logical clock: seeing a higher term makes a server step down, which is how a partitioned stale leader learns it was replaced.
- Randomised election timeouts (paper: 150-300 ms; etcd defaults: 100 ms heartbeat, 1000 ms election timeout) make split votes rare.
- AppendEntries carries the previous entry's index and term; on mismatch the leader backs up and overwrites follower logs. The leader's log always wins.
- Safety rule: servers only vote for candidates whose log is at least as up to date; a leader only commits entries from its own term directly (hence the no-op on election).
- Production costs: majority round trip plus fsync per write (slow disks are the top etcd problem), ReadIndex for linearizable reads, snapshots plus InstallSnapshot, one-at-a-time membership changes, and pre-vote to avoid disruptive rejoining nodes.

## Worth learning next

- etcd tuning and health signals for Kubernetes control planes.
- Kafka KRaft controller quorum and how metadata is replicated.
