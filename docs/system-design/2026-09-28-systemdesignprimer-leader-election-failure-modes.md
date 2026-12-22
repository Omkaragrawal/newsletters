---
title: "Leader Election Failure Modes"
source: "System Design Primer"
date: 2026-09-28
topic: system-design
tags: [leader-election, split-brain, consensus, fencing-tokens, distributed-systems]
link: "https://systemdesignprimer.substack.com/p/leader-election-failure-modes"
gmail_thread: "1a0e7251f6438cd4"
---

## Summary

Explains split-brain in globally distributed clusters: two nodes both act as leader because each has a locally correct view that the other is unreachable. Majority quorums (Raft, Paxos) stop two leaders being elected at once, and term numbers let rejoining nodes reject stale messages, but neither stops an already-elected leader that lost the majority from serving writes to clients still routed to it. Asymmetric, partial cross-region partitions make this common. The fixes are fencing tokens checked by every downstream writer, or leader leases that make the old leader step down (which rely on bounded clock drift).

## Key takeaways

- Every storage or lock service a leader writes to should reject writes carrying a fencing token lower than the highest it has seen; otherwise a stale leader can still corrupt data.
- Quorums guarantee at most one leader per term, not that the previous leader knows it was replaced.
- Leader leases make a leader stop serving after a fixed window without majority contact, but depend on clocks not drifting too far.
- Watch for term numbers jumping by more than one quickly (flapping elections), bimodal write latency clustered at the lease timeout, and any nonzero fencing-token rejection count.
- The worst split-brain shows no errors: two conflicting values for one key, both accepted.

## Links

- [Leader Election Failure Modes](https://systemdesignprimer.substack.com/p/leader-election-failure-modes) — the post itself.

## Worth learning next

- Raft terms and log matching in detail.
- Fencing tokens with ZooKeeper/etcd locks; consistent hashing as a way to avoid elections.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/leader-election-failure-modes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e7251f6438cd4)
