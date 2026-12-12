---
title: "Leader Election Explained: Leases, Fencing Tokens and Split Brain"
source: "The Coding Gopher"
date: 2026-11-20
topic: system-design
tags: [leader-election, distributed-locks, fencing-tokens, etcd, kubernetes, zookeeper]
link: "https://thecodinggopher.substack.com/p/leader-election-explained"
gmail_thread: "1a1f59cbb397a3dc"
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

## Links

- [Leader Election Explained: Leases, Fencing Tokens and Split Brain](https://thecodinggopher.substack.com/p/leader-election-explained) — The article itself; it has no outbound references. It shows how to elect a single leader with a lease in a consistent store, gives recipes for etcd, Kubernetes Lease objects, ZooKeeper and Postgres, and explains why a paused leader can still corrupt data unless storage checks fencing tokens.

## Packages and tools

- [etcd](https://etcd.io/) — Raft-backed key-value store; its concurrency package and `etcdctl elect` implement lease-based election, and its revision numbers can serve as fencing tokens. · area: databases-orms
- [Kubernetes](https://kubernetes.io/) — Orchestrator with coordination.k8s.io Lease objects used by kube-controller-manager for leader election (15 s lease, 10 s renew deadline, 2 s retry). · area: devops-infra
- [client-go](https://github.com/kubernetes/client-go) — Go client library for Kubernetes whose leaderelection package wraps the Lease recipe. · area: devops-infra
- [Apache ZooKeeper](https://zookeeper.apache.org/) — Coordination service; ephemeral sequential znodes give a leader election recipe and zxid gives a fencing number. · area: devops-infra
- [PostgreSQL](https://www.postgresql.org/) — Database option for election via pg_try_advisory_lock or a conditionally updated lease row. · area: databases-orms
- [Redis](https://redis.io/) — In-memory store; a single-key `SET ... NX PX` lock is presented as fine for efficiency but not for correctness. · area: databases-orms

## Worth learning next

- Leader election for Node.js workers on Kubernetes using Lease objects.
- Implement fencing tokens in Postgres for a singleton job runner.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/leader-election-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f59cbb397a3dc)
