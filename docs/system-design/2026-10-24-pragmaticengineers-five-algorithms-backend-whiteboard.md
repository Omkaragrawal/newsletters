---
title: "Five Algorithms Every Backend Engineer Should Be Able to Whiteboard"
source: "Pragmatic Engineers"
date: 2026-10-24
topic: system-design
tags: [consistent-hashing, bloom-filters, token-bucket, caching, raft, system-design-interview]
link: "https://pragmaticengineers.substack.com/p/five-algorithms-every-backend-engineer"
gmail_thread: "1a16b60b3e1f8ea4"
---

## Summary

The post covers five building blocks that sit inside most distributed systems and come up in senior system design interviews: consistent hashing, Bloom filters, the token bucket, the LRU cache and Raft consensus. For each it gives the problem, the mechanism, the complexity, the failure mode and real systems that use it. It then shows how all five fit together in one distributed key-value store. The advice is to answer in the order problem, mechanism, complexity, failure mode, real example, rather than reciting definitions.

## Key takeaways

- hash(key) % N remaps almost every key when N changes; a hash ring remaps about 1/N, and 100-200 virtual nodes per server even out the load.
- A Bloom filter (m bits, k hashes) gives no false negatives, tunable false positives (about 9.6 bits per element for 1%) and no deletions; Cassandra and Bigtable use it to skip disk reads for missing keys.
- A token bucket enforces an average rate while allowing bursts up to capacity; distributed versions need an atomic Redis Lua check-and-decrement, plus a fail-open or fail-closed decision for when Redis is down.
- LRU gets O(1) get, put and evict with a hash map plus a doubly linked list; Redis uses a sampled approximation, and LFU handles one-off sequential scans better.
- Raft elects a leader with randomized timeouts and commits writes once a majority acknowledges them; 3 nodes tolerate 1 failure and 5 tolerate 2, and etcd (Kubernetes state) runs on it.
- Raft's costs are a single-leader write bottleneck and a latency floor of one round trip to a quorum, which hurts across regions.

## Links

- [Five Algorithms Every Backend Engineer Should Be Able to Whiteboard](https://pragmaticengineers.substack.com/p/five-algorithms-every-backend-engineer) — The post has no outbound content links; it explains consistent hashing, Bloom filters, the token bucket, the LRU cache and Raft, each with its problem, mechanism, complexity, failure mode and production users, then combines them into one distributed key-value store.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store; used for distributed token-bucket rate limiting with atomic Lua scripts, sampled LRU/LFU eviction under maxmemory, and Redis Cluster key distribution. · area: databases-orms
- [Memcached](https://memcached.org/) — Distributed memory cache with approximate slab-based LRU eviction. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column database that uses a consistent-hash ring with virtual nodes and Bloom filters on SSTables. · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Managed key-value database cited as a consistent-hashing user. · area: databases-orms
- [Google Cloud Bigtable](https://cloud.google.com/bigtable) — Wide-column store that checks Bloom filters to skip disk reads for missing keys. · area: databases-orms
- [etcd](https://etcd.io/) — Raft-based key-value store that holds Kubernetes cluster state. · area: devops-infra
- [Kubernetes](https://kubernetes.io/) — Container orchestrator whose every config write goes through Raft in etcd. · area: devops-infra
- [CockroachDB](https://www.cockroachlabs.com/) — Distributed SQL database that runs one Raft group per data range. · area: databases-orms
- [TiKV](https://tikv.org/) — Distributed key-value storage layer behind TiDB, built on Multi-Raft. · area: databases-orms
- [Amazon API Gateway](https://aws.amazon.com/api-gateway/) — Managed API front door named as a production token-bucket rate limiter. · area: http-networking

## Worth learning next

- Implementing a Redis Lua token bucket rate limiter for a Node.js API
- How Kafka's KRaft mode applies Raft-style consensus to cluster metadata
- etcd quorum sizing and its effect on Kubernetes control-plane availability

## Source

- Issue on the web: https://pragmaticengineers.substack.com/p/five-algorithms-every-backend-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a16b60b3e1f8ea4)
