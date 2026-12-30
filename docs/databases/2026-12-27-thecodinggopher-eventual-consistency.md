---
title: "Eventual Consistency"
source: "The Coding Gopher"
date: 2026-12-27
topic: databases
tags: [eventual-consistency, consistency, linearizability, cap-theorem, replication]
link: "https://thecodinggopher.substack.com/p/eventual-consistency"
gmail_thread: "1a2b45ede80de449"
---

## Summary

Explains what eventual consistency actually promises: if writes stop, every replica converges on the same value, with no bound on how long that takes and no promise about what a read returns meanwhile. It contrasts this with the two common strong models, sequential consistency and linearizability, and explains why systems pick eventual consistency: coordinating every replica before acking costs latency and becomes impossible during a partition, which is the CAP fork. The emailed part stops before the sections on how replicas catch up and on conflicting writes (the rest is behind the paywall).

## Key takeaways

- Eventual consistency is a liveness guarantee (something good will happen: replicas converge), not a safety guarantee; it says nothing about how long convergence takes or what a read returns during the gap, which may be old, new or differ by replica.
- Sequential consistency gives every process the same single order of operations, respecting each client's own order but not real time; linearizability adds real time, so an operation that finished before another started must appear before it.
- Strong consistency means coordinating before a write counts as done (acks, a consensus round or a single leader); that costs latency and, during a network partition, becomes impossible rather than just slow.
- Eventually consistent systems accept writes locally, return success at once and propagate in the background, choosing availability under partition, which is exactly the CAP trade-off.

## Worth learning next

- Conflict resolution under eventual consistency: last-write-wins and clock skew, vector clocks, CRDTs.
- Session guarantees (read-your-writes, monotonic reads) that make eventual consistency tolerable for users.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/eventual-consistency
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b45ede80de449)
