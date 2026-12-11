---
title: "Day 186: Version Vectors — Untangling Who Wrote What, When"
source: "System Design Course"
date: 2026-10-15
topic: system-design
tags: [vector-clocks, conflict-resolution, dynamo, replication, eventual-consistency]
link: "https://sdcourse.substack.com/p/day-186-version-vectors-untangling"
---

## Summary

This lesson in the log-processing course tackles what happens when two nodes accept writes to the same key during a network partition. Last-write-wins by timestamp silently drops data because clocks drift, so the lesson builds a version vector service that detects concurrent writes instead. Each node keeps a counter per node ID, increments its own on each write and merges by taking the per-node maximum; comparing two vectors tells you whether one history includes the other or whether the writes were concurrent. Concurrent writes are stored as siblings and resolved later by the application or a human, following the Dynamo, Riak and Voldemort approach. The email covers the concept and architecture; the implementation details are cut off.

## Key takeaways

- Timestamps cannot tell you causality; last-write-wins can keep the stale write and drop the newer one.
- A version vector is a map of node ID to counter, with no wall-clock time involved.
- Comparing vectors gives four outcomes: equal, A after B, B after A, or concurrent.
- Only the concurrent case is a real conflict; when one vector dominates, the older value can be safely overwritten.
- Store concurrent values as siblings and expose a resolve operation that writes a merged value superseding all of them.
- Clients send back the version context they read, so the server knows what history the new write has seen.
- Retries routed to a different node during a brief partition are a common way such conflicts arise.

## Worth learning next

- Compare version vectors with CRDTs, which merge automatically, and with the conditional writes DynamoDB uses today.
- Think about where concurrent writes can happen in your own services (multi-region writes, retries to different pods) and whether last-write-wins is acceptable there.
