---
title: "How Raft Consensus Works, Step by Step"
source: "The Coding Gopher"
date: 2026-11-19
topic: system-design
tags: [raft, consensus, etcd, distributed-systems, leader-election]
link: "https://thecodinggopher.substack.com/p/raft-consensus-step-by-step"
gmail_thread: "1a1f0772c0499ab0"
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

## Links

- [How Raft Consensus Works, Step by Step](https://thecodinggopher.substack.com/p/raft-consensus-step-by-step) — The article itself; it has no outbound references. It explains Raft's terms, randomised leader elections, log replication with consistency checks and the up-to-date-log voting rule, then the practical costs in etcd, Consul, CockroachDB, TiKV and Kafka KRaft such as fsync latency, linearizable reads, snapshots and membership changes.

## Packages and tools

- [etcd](https://etcd.io/) — Raft-based key-value store that holds Kubernetes cluster state; the article quotes its 100 ms heartbeat and 1000 ms election timeout defaults. · area: databases-orms
- [Kubernetes](https://kubernetes.io/) — Container orchestrator whose control plane depends on etcd and therefore on Raft. · area: devops-infra
- [Consul](https://developer.hashicorp.com/consul) — HashiCorp service discovery and config store that uses Raft for its server quorum. · area: devops-infra
- [CockroachDB](https://www.cockroachlabs.com/) — Distributed SQL database that runs a Raft group per data range. · area: databases-orms
- [TiKV](https://tikv.org/) — Distributed transactional key-value store built on Raft. · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform whose KRaft mode replaces ZooKeeper with a Raft-based controller quorum. · area: messaging-queues
- [Apache ZooKeeper](https://zookeeper.apache.org/) — Coordination service that Kafka used before KRaft. · area: devops-infra

## Worth learning next

- etcd tuning and health signals for Kubernetes control planes.
- Kafka KRaft controller quorum and how metadata is replicated.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/raft-consensus-step-by-step
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f0772c0499ab0)
