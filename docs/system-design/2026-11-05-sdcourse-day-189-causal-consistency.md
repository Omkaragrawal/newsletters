---
title: "Day 189: Causal Consistency — Preserving Cause and Effect Across a Cluster"
source: "System Design Course"
date: 2026-11-05
topic: system-design
tags: [consistency, vector-clocks, replication, distributed-systems]
link: "https://sdcourse.substack.com/p/day-189-causal-consistency-preserving-837"
gmail_thread: "1a1ab2f00c9ba813"
---

## Summary

Day 189 of the distributed log-processing course builds a five-node key-value store with causal consistency, a middle ground between eventual consistency and the expensive linearizability built the day before. Writes can declare dependencies (a reply depends on its post), and vector clocks ensure no node ever shows an effect before its cause, even with out-of-order delivery. The email covers the core idea and architecture; the full implementation is online.

## Key takeaways

- Events are causally related if one could have influenced the other; writes on different nodes with no shared history are concurrent and need no ordering.
- With vector clocks, A happened-before B if A's clock is <= B's in every position and strictly less in at least one.
- Delivery check: a replicated write is applied only if it is the next expected message from its origin and all its other dependencies have already been applied locally; otherwise it waits in a pending buffer.
- After each apply, rescan the buffer, since one delivery can unblock a cascade of queued writes.
- Don't trust a client's dependency context blindly: a node must hold a write until it has actually received the writes it depends on, or other readers could see the reply before the post.
- Systems like Slack and Discord use causal ordering for threads and audit trails while letting unrelated channels interleave.

## Links

- [Day 189: Causal Consistency — Preserving Cause and Effect Across a Cluster](https://sdcourse.substack.com/p/day-189-causal-consistency-preserving-837) — The lesson itself; the free part explains happened-before with vector clocks, shows the delivery check, and describes holding writes in a pending buffer until their dependencies arrive, then stops at a paywall after the architecture.

## Worth learning next

- How Kafka's per-partition ordering can provide causal order when related events share a key.
- MongoDB causally consistent sessions or similar database features.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-189-causal-consistency-preserving-837
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ab2f00c9ba813)
