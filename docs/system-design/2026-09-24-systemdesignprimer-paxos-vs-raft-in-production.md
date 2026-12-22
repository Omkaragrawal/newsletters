---
title: "Paxos vs. Raft in Production"
source: "System Design Primer"
date: 2026-09-24
topic: system-design
tags: [raft, paxos, consensus, leader-election, distributed-systems]
link: "https://systemdesignprimer.substack.com/p/paxos-vs-raft-in-production"
gmail_thread: "1a0d28a1487b7597"
---

## Summary

A short teaser on a Raft failure mode: a follower partitioned for a few seconds keeps starting elections and bumping its term, then on rejoin forces a healthy leader to step down because Raft elects by highest term. The fix in some implementations is a pre-vote round. The full Paxos vs Raft deep dive is promised for a later week.

## Key takeaways

- Check whether the Raft library behind your database or service mesh has pre-vote enabled: without it, a node returning from a partition with an inflated term can depose a healthy leader.
- An isolated Raft node cannot tell its term is stale, so it raises it on every failed election (every ~150 ms in the example).
- Pre-vote makes a node check it could win before incrementing its term, keeping isolated nodes quiet when they rejoin.
- The post says this disruption is a documented cause behind real etcd and Consul incidents.

## Links

- [Paxos vs. Raft in Production](https://systemdesignprimer.substack.com/p/paxos-vs-raft-in-production) — The teaser post (not read: from issue text).

## Packages and tools

- [etcd](https://etcd.io) — Raft-based key-value store named in the incidents · area: databases-orms
- [Consul](https://www.consul.io) — Service discovery and mesh tool using Raft · area: devops-infra

## Worth learning next

- Read the Raft paper's leader election section and the pre-vote extension.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/paxos-vs-raft-in-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d28a1487b7597)
