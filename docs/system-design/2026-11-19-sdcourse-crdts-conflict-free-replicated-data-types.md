---
title: "Day 191: CRDTs — Data Types That Resolve Their Own Conflicts"
source: "System Design Course from Systemdr"
date: 2026-11-19
topic: system-design
tags: [crdt, eventual-consistency, gossip, replication]
link: "https://sdcourse.substack.com/p/day-191-crdts-data-types-that-resolve"
---

## Summary

Part of a hands-on course building a distributed log-processing system, this lesson replaces hand-written timestamp conflict resolution with CRDTs. It implements GCounter, PNCounter, LWW-Register and OR-Set across five nodes that reconcile through a gossip pull endpoint, and explains why the merge algebra guarantees convergence without locks or quorums.

## Key takeaways

- A CRDT merge must be commutative, associative and idempotent (a join-semilattice), so order, grouping and duplicate gossip delivery don't matter.
- GCounter keeps per-node counts, merges by per-node max and sums; it can't decrement.
- PNCounter pairs two GCounters (increments and decrements) to support values that go down.
- LWW-Register keeps the latest timestamp with node id as tiebreaker; it silently discards the losing write, so use it only for fields where that is acceptable.
- OR-Set tags every add uniquely and removes only observed tags, so a concurrent re-add survives; the cost is storing tag history.
- CRDTs are an alternative to quorum writes when availability matters more than coordination (Riak, Redis CRDT modules, Automerge, Yjs).

## Worth learning next

- Yjs or Automerge in Node.js for collaborative features.
- Delta-state CRDTs and tombstone garbage collection.
