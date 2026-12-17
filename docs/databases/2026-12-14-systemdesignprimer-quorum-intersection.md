---
title: "Quorum Intersection: Why Two Wrong Answers Can't Both Win"
source: "System Design Primer"
date: 2026-12-14
topic: databases
tags: [quorum, replication, consistency, cassandra, distributed-systems]
link: "https://systemdesignprimer.substack.com/p/quorum-intersection-why-two-wrong"
gmail_thread: "1a272d1586163681"
---

## Summary

Replication stays correct because of one rule: every set of nodes that can accept a write must share at least one node with every set that can serve a read (R + W > N). The lesson explains why majorities give both fault tolerance and fresh reads, why odd cluster sizes matter, and three common setups that look like quorums but lose the overlap: local quorums, sloppy quorums with hinted handoff, and timestamp tie-breaking. It ends with the dashboard signals that show overlap failing.

## Key takeaways

- Overlap breaks silently with Cassandra's LOCAL_QUORUM across regions: a local majority write in one datacenter and a local majority read in another share no node, so you are running on eventual consistency whether or not anyone chose it.
- R + W > N guarantees overlap; majorities (floor(N/2) + 1) on both sides let 5 nodes survive 2 failures. A 4-node cluster also needs 3 and survives only 1, so the fourth node buys nothing.
- Sloppy quorums count a stand-in node's hinted write as acknowledged, but normal reads don't ask the stand-in, so overlap is missing until the hint is delivered; watch hint backlog.
- Overlap is not ordering: with last-write-wins on wall-clock timestamps, a few milliseconds of clock skew can make the older write win.
- A write that reached 2 of 5 nodes before the client timed out is neither committed nor cancelled; only consensus protocols (Raft terms and log positions) give it a clear fate.
- With majority writes, p99 write latency follows the third-fastest of five replicas, so one slow replica hides for weeks and a second one makes p99 jump overnight.

## Links

- [Quorum Intersection: Why Two Wrong Answers Can't Both Win](https://systemdesignprimer.substack.com/p/quorum-intersection-why-two-wrong) — The lesson itself, with no outbound links; it covers the R + W > N rule, where overlap disappears in practice, and the metrics to watch (read repair mismatch rate, hint backlog, "not enough replicas" errors).

## Worth learning next

- Cassandra consistency levels (QUORUM, LOCAL_QUORUM, EACH_QUORUM) and when each is safe
- Raft log replication and how it settles partial writes
- Hybrid logical clocks as a safer tie-breaker than wall-clock timestamps

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/quorum-intersection-why-two-wrong
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a272d1586163681)
