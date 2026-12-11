---
title: "Day 190: Eventual Consistency With Conflict Resolution"
source: "Hands On System Design (sdcourse)"
date: 2026-11-12
topic: system-design
tags: [eventual-consistency, vector-clocks, gossip, conflict-resolution, distributed-systems]
link: "https://sdcourse.substack.com/p/day-190-eventual-consistency-with"
---

## Summary

A hands-on lesson building a 5-node leaderless key-value store where every node accepts writes locally, gossips full state to a random peer on a timer, and resolves concurrent writes deterministically. It uses vector clocks to tell ordered updates from genuine conflicts, applies last-write-wins for conflicts and logs every resolution so overwritten values are auditable.

## Key takeaways

- Eventual consistency only promises convergence once writes stop; it says nothing about when, or which value wins meanwhile, and the latter is what causes incidents.
- Vector clock comparison has three outcomes: one dominates (just take it, no conflict), equal (no-op), or concurrent (real conflict).
- On a concurrent conflict, after picking a winner merge the clocks component-wise (max) so the resolved entry dominates both parents; otherwise the same pair is flagged as concurrent again next gossip round.
- Last-write-wins by physical timestamp (node ID as tiebreaker) is simple but silently drops legitimate concurrent writes; Dynamo instead kept siblings for client-side merge (the shopping-cart example), and CRDTs avoid picking a loser.
- Log every resolution (both values, reason) to a conflicts table; an unlogged resolver is undebuggable when someone's change "disappears".
- Deletes need tombstones so they propagate via gossip instead of being resurrected.

## Worth learning next

- DynamoDB and Cassandra consistency settings (eventual vs strong reads, tunable quorum) for backend services.
- CRDTs for mergeable state such as counters and sets.
