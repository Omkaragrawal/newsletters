---
title: "Quorum Reads/Writes"
source: "System Design Primer"
date: 2026-10-12
topic: databases
tags: [consistency, distributed-systems, dynamo, latency]
link: "https://systemdesignprimer.substack.com/p/quorum-readswrites"
gmail_thread: "1a12f3e5ab89c021"
---

## Summary

An explainer on quorum replication in Dynamo-style databases, framed around the confusing case where a client writes, gets an ack, and then reads back an old value. It explains why waiting for every replica wrecks latency, why writing to one replica loses data, and how choosing N, W and R with W + R > N gives overlap without locks. The emailed part stops after the core overlap argument (the rest of the post is behind the paywall).

## Key takeaways

- N, W and R are not a durability knob but a per-request trade between staleness and waiting on slow or dead nodes.
- Requiring all N acks makes write latency equal to the slowest replica; under load some node is always slow (GC pause, compaction, network blip), so p50 effectively becomes p99.
- Acking after one replica is fast but a crash before replication loses the "successful" write.
- With W + R > N, any write set and any read set must share at least one node, so a read sees the latest acked write; e.g. N=3, W=2, R=2.
- No locks or fixed leader are needed: the specific nodes in each quorum can differ per request, so there's no single point of failure.
- Stale reads after an acked write usually mean the configuration (e.g. W + R <= N, or sloppy quorums) allows them, not that a node is broken.

## Links

- [Quorum Reads/Writes](https://systemdesignprimer.substack.com/p/quorum-readswrites) — The post itself, which has no outbound links. Its free part explains why waiting on all replicas or on just one both fail, and why W + R > N guarantees the read and write sets share a node; the rest of the post is for paid subscribers.

## Worth learning next

- Sloppy quorums, hinted handoff and read repair in Cassandra and DynamoDB.
- DynamoDB's eventually vs strongly consistent reads and their cost.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/quorum-readswrites
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12f3e5ab89c021)
