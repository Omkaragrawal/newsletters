---
title: "Leader Election Explained: Leases, Fencing Tokens and Split Brain"
source: "The Coding Gopher"
date: 2026-11-20
topic: system-design
tags: [leader-election, distributed-locks, fencing-tokens, etcd, kubernetes, zookeeper]
link: "https://thecodinggopher.substack.com/p/leader-election-explained"
---

## Summary

Explains how to make exactly one process act at a time (cron schedulers, controllers, primaries) by holding a time-limited lease in a strongly consistent store, with concrete recipes for etcd, Kubernetes Lease objects, ZooKeeper and Postgres. The key point is that leases alone can't prevent split brain after a long pause; fencing tokens checked by storage are what keep data safe.

## Key takeaways

- Delegate the decision to a consensus-backed store (etcd, ZooKeeper) or a database that serialises writes; peers can't tell "dead" from "partitioned" on their own.
- A lease is leadership with a TTL acquired by atomic compare-and-set; failover takes about one lease duration (Kubernetes controller-manager: 15 s lease, 10 s renew deadline, 2 s retry).
- ZooKeeper recipe: ephemeral sequential znodes, lowest number leads, each candidate watches only its predecessor to avoid a thundering herd.
- Postgres options: `pg_try_advisory_lock` for the session, or a row with holder/expiry updated conditionally.
- A paused leader (GC, VM migration) can wake after losing its lease and keep writing; checking the lease before each write doesn't help.
- Fencing tokens: a monotonically increasing number per grant, sent with every write; storage rejects lower tokens (etcd revision, ZooKeeper zxid, a `fence_token` column). A single-key Redis lock is fine only for efficiency, not correctness.

## Worth learning next

- Leader election for Node.js workers on Kubernetes using Lease objects.
- Implement fencing tokens in Postgres for a singleton job runner.
