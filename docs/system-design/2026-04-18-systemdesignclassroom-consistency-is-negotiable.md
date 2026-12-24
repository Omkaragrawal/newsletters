---
title: "Consistency is negotiable. But the bill always lands somewhere."
source: "System Design Classroom"
date: 2026-04-18
topic: system-design
tags: [consistency, cap-theorem, quorum, replication, distributed-systems, trade-offs]
link: "https://newsletter.systemdesignclassroom.com/p/consistency-is-negotiable-but"
gmail_thread: "19da0624849ffcfb"
---

## Summary

An explainer on choosing consistency per workflow instead of per system. It defines consistency as what readers may see after a write, explains why replication turns it into a coordination cost (CAP during partitions, PACELC's latency trade-off otherwise), and walks through linearizable, causal and eventual consistency and quorum reads/writes. A checkout example shows strict guarantees for inventory, payment and order creation with asynchronous, eventually consistent side effects, followed by common mistakes and a short decision framework.

## Key takeaways

- Ask "what is the weakest model that still protects us from unacceptable wrongness?", not "what is the strongest we can afford"; assign the guarantee per workflow (billing, search and notifications can each differ).
- Linearizability (every read after a committed write sees it, one global order) fits ledgers, locks, seat or inventory allocation and leader election, but needs synchronous coordination, so slow nodes or partitions add latency or force rejections.
- Causal consistency only orders operations that depend on each other (a comment never appears before its post), which is cheaper than a global order and fits feeds, threads and collaborative editing.
- Eventual consistency is right when brief staleness is harmless (like counts, analytics, search indexes), but you must state how long "eventual" may be.
- Quorum: with N replicas, W write acks and R read replicas, R + W > N guarantees overlap with a node holding the latest write, but not linearizability on its own; you still need read repair, version vectors or consensus to pick the newest value.
- Keep the strict part small: in checkout, inventory, payment and order commit are strongly consistent; analytics, search indexing and recommendations update asynchronously and must never block the commit.
- Even eventually consistent systems owe users read-your-own-writes, usually via sticky sessions, session routing or temporary client state rather than stronger global consistency.

## Worth learning next

- Read-your-writes and monotonic-read guarantees with read replicas in PostgreSQL or DynamoDB.
- The outbox pattern and Kafka for moving checkout side effects off the critical path.
- Version vectors and read repair in Dynamo-style stores such as Cassandra.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/consistency-is-negotiable-but
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19da0624849ffcfb)
