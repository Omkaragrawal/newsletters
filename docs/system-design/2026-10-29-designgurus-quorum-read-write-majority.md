---
title: "Quorum in System Design: Read, Write, and Majority Quorums Explained"
source: "System Design Nuggets"
date: 2026-10-29
topic: system-design
tags: [quorum, replication, consistency, distributed-systems, consensus]
link: "https://designgurus.substack.com/p/quorum-in-system-design-read-write"
gmail_thread: "1a1883ca2a701cdd"
---

## Summary

A quorum is the minimum number of nodes that must take part in an operation for it to count, chosen so any two quorums overlap and a later decision always includes knowledge of an earlier committed one. The guide explains majority quorums and why clusters should have an odd number of nodes. It then covers tunable read/write quorums (R + W > N) in replicated stores such as Cassandra, Riak and DynamoDB, and how coordinators carry out quorum reads and writes. The email copy ends at the start of the consensus section, so these notes cover the first two parts.

## Key takeaways

- Majority quorum = floor(N/2) + 1; any two majorities must share a node, so no committed decision is ever fully forgotten.
- A majority-quorum cluster tolerates floor((N-1)/2) failures: 3 nodes tolerate 1, 5 tolerate 2, 7 tolerate 3.
- Use odd cluster sizes: 4 nodes tolerate only one failure like 3 nodes, cost more, and can split into a tie where neither side has a majority.
- For N replicas, R + W > N guarantees every read set overlaps every write set, so the reader returns the newest version among responses.
- With N = 3: R=2/W=2 is balanced; R=1/W=3 favours reads but one failure blocks writes; R=3/W=1 favours writes but risks loss; R=1/W=1 is only eventually consistent.
- Cassandra exposes ONE, QUORUM, ALL and LOCAL_QUORUM (quorum inside one data centre to avoid cross-region latency) per request.
- Coordinators send writes to all N replicas but wait only for W acks; reads wait for R responses and pick the highest version, with lagging replicas repaired later.

## Links

- [Quorum in System Design: Read, Write, and Majority Quorums Explained](https://designgurus.substack.com/p/quorum-in-system-design-read-write) — The article itself, which has no outbound content links. It explains majority quorums, odd cluster sizes and tunable R + W > N quorums with coordinator behaviour, and the paywall falls at the start of the part on quorums in consensus.

## Packages and tools

- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column database whose per-request consistency levels (ONE, QUORUM, ALL, LOCAL_QUORUM) are the article's tuning example · area: databases-orms
- [Riak KV](https://github.com/basho/riak) — Dynamo-style distributed key-value store cited as using tunable read and write quorums · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — AWS managed key-value store, named alongside Cassandra and Riak as a replicated store that uses read and write quorums · area: databases-orms

## Worth learning next

- Raft and how its leader election and log commit rely on majority quorums (etcd, Kafka KRaft).
- Sloppy quorums, hinted handoff and read repair in Dynamo-style databases.

## Source

- Issue on the web: https://designgurus.substack.com/p/quorum-in-system-design-read-write
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1883ca2a701cdd)
