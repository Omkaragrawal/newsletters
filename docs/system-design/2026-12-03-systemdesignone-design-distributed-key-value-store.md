---
title: "System Design Interview Question: Design a Distributed Key-Value Store"
source: "System Design One (Neo Kim)"
date: 2026-12-03
topic: system-design
tags: [key-value-store, dynamo, quorum, consistent-hashing, lsm-tree, system-design-interview]
link: "https://newsletter.systemdesign.one/p/key-value-store-system-design"
gmail_thread: "1a23bdf8f01243ef"
---

## Summary

A guest walkthrough of the classic "design a distributed key-value store" interview, using a Dynamo-style shopping cart as the running example. The free portion covers requirements, back-of-the-envelope sizing, the high-level architecture (coordinator in every node, gossip membership, strongly consistent metadata store), API design and the full write and read paths. Deep dives on partitioning, quorums, conflict resolution and storage are paywalled.

## Key takeaways

- Sizing: 10B keys x ~1 KB x 3 replicas plus 50% headroom is about 45 TB, but throughput (1.65M replica ops/s at peak) sets node count: about 42 nodes, rounded to 64 to survive losing one of three AZs. Throughput, not storage, sizes the cluster.
- Put the coordinator in every storage node (Dynamo/Cassandra style) to avoid an extra hop; partition-aware clients can skip the load balancer at the cost of map freshness.
- Liveness via gossip; ownership map in a small strongly consistent store (etcd/ZooKeeper/Raft). Separate control plane (rare changes) from data plane (every request) so data keeps flowing if control is down.
- Leaderless with tunable consistency favours availability for carts; leader-based gives simpler ordering but pauses writes during election.
- API details: opaque version tokens, concurrent versions returned as siblings, If-Match compare-and-swap (412 on mismatch), idempotency keys because a timeout does not mean failure, batches are not transactions.
- Write path: commit log + memtable on each replica, ack after W=2 of 3, hinted handoff for down replicas. Read path: full value from one replica plus digest from another, Bloom filters to skip SSTables, read repair on mismatch.

## Links

- [System Design Interview Question: Design a Distributed Key-Value Store](https://newsletter.systemdesign.one/p/key-value-store-system-design) — The guest post itself, which has no outbound content links beyond the guest author's own channel; the free part covers requirements, estimates that size a 64-node cluster, the leaderless high-level design, the API, the data model and the write and read paths, and the hash ring, quorum, storage engine and failure-handling deep dives are for paid subscribers.

## Packages and tools

- [Apache Cassandra](https://cassandra.apache.org) — Leaderless wide-column store built on Dynamo ideas; its drivers use token-aware routing to skip a hop. · area: databases-orms
- [Riak KV](https://github.com/basho/riak) — Dynamo-style store that returns concurrent versions as siblings for the client to merge. · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — AWS managed key-value store, compared with Dynamo and Cassandra in the design choices. · area: databases-orms
- [etcd](https://github.com/etcd-io/etcd) — Raft-based consistent store suggested for holding the partition map. · area: databases-orms
- [Apache ZooKeeper](https://zookeeper.apache.org) — Coordination service offered as an alternative home for cluster metadata. · area: devops-infra
- [gRPC](https://grpc.io) — Binary RPC over HTTP/2 used between nodes and partition-aware clients. · area: http-networking

## Worth learning next

- Consistent hashing with virtual nodes and quorum math (R + W > N) and its limits for linearizability.
- How DynamoDB's design diverged from the original Dynamo paper.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/key-value-store-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23bdf8f01243ef)
