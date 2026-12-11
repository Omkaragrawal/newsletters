---
title: "Day 194: Sloppy Quorums and Hinted Handoff"
source: "System Design Course (sdcourse)"
date: 2026-12-10
topic: databases
tags: [quorum, dynamo, replication, eventual-consistency, cassandra]
link: "https://sdcourse.substack.com/p/day-194-sloppy-quorums-and-hinted"
---

## Summary
A hands-on lesson that builds a 5-node, Dynamo-style log store (N=3, W=2, R=2 on a consistent hash ring) with sloppy quorums and hinted handoff. When home replicas are unreachable, the coordinator keeps walking the ring and has healthy stand-in nodes accept the write. Each stand-in stores the write with a hint naming the real owner and delivers it back once the owner recovers. The lesson is upfront about the cost: during a partition, read and write sets can stop overlapping, so a "quorum" read can return stale data.

## Key takeaways
- R + W > N only guarantees overlap if just the key's home replicas may vote. A partition can make a strict W impossible and block writes.
- A sloppy quorum takes W acks from the first N healthy nodes on the ring walk. Write availability improves, but read/write overlap is no longer guaranteed, leaving only eventual convergence.
- Stand-ins keep hinted writes apart from their own data and run a background loop that groups hints by owner and delivers them after the partition heals. Vector clocks resolve the merge.
- Read repair and sibling versions handle the divergence that sloppy writes create.
- In practice: Riak is sloppy by default but supports pw/pr primary-replica minimums. In Cassandra, hints count toward the consistency level only at ANY; QUORUM stays strict.
- Fine for a shopping cart, not for an account balance.

## Worth learning next
- The Amazon Dynamo paper (2007)
- Vector clocks and conflict resolution with siblings
- Cassandra consistency levels and hinted handoff settings
