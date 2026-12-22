---
title: "Distributed Locking (ZooKeeper/etcd)"
source: "System Design Primer"
date: 2026-09-30
topic: system-design
tags: [distributed-locks, zookeeper, etcd, fencing-tokens, consensus]
link: "https://systemdesignprimer.substack.com/p/distributed-locking-zookeeperetcd"
gmail_thread: "1a0f17246da48a5d"
---

## Summary

Explains why distributed locks from ZooKeeper or etcd can still let two workers act at once, as in a double-charged payment during a deploy. A lock is a lease kept alive by heartbeats (ZooKeeper sessions with ephemeral nodes, etcd leases with KeepAlive); a GC pause or CPU throttling longer than the timeout makes the service release the lock while the paused process still believes it holds it. Consensus (Raft in etcd, ZAB in ZooKeeper) keeps lock state from forking, unlike a single database row behind failover. The fix is fencing tokens checked by the protected resource, plus monitoring that catches the problem early.

## Key takeaways

- Every resource a lock protects must check a monotonically increasing fencing token and reject writes with an older token; the lock alone cannot stop a paused former holder.
- Longer timeouts trade false expirations for slower detection of real failures; they don't remove the problem.
- ZooKeeper lock recipe: create an ephemeral sequential node under the lock path, hold the lock if yours is lowest, otherwise watch only the node just below yours (no herd effect, no polling).
- A lock row in a replicated database can split-brain when the primary fails over with stale state.
- Monitor session/lease expiration counts against GC-pause and CPU-throttle metrics, and watch-fired latency; two different tokens touching the same key within milliseconds is the bug caught in the act.
- Ask what happens to every line after `lock.acquire()` if the lock silently expired just before it.

## Links

- [Distributed Locking (ZooKeeper/etcd)](https://systemdesignprimer.substack.com/p/distributed-locking-zookeeperetcd) — the post itself.

## Packages and tools

- [Apache ZooKeeper](https://zookeeper.apache.org/) — Coordination service with ephemeral sequential znodes and watches. · area: devops-infra
- [etcd](https://etcd.io/) — Raft-based key-value store with leases and a lock API in its concurrency package. · area: devops-infra

## Worth learning next

- Martin Kleppmann's analysis of distributed lock safety and Redlock.
- Lease-based leader election in Kubernetes.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/distributed-locking-zookeeperetcd
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f17246da48a5d)
