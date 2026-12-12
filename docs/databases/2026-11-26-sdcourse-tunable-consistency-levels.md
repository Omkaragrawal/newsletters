---
title: "Day 192: Tunable Consistency Levels — Let the Caller Choose the Trade-Off"
source: "System Design Course (systemdr)"
date: 2026-11-26
topic: databases
tags: [consistency, replication, distributed-systems, vector-clocks]
link: "https://sdcourse.substack.com/p/day-192-tunable-consistency-levels"
gmail_thread: "1a2170970d1e239c"
---

## Summary

A hands-on lesson that builds a per-request consistency API over a 5-node replicated store: each read or write carries a level of eventual, bounded staleness, session or strong, and the coordinator changes its replication behaviour accordingly. It argues that one cluster-wide consistency setting is a mistake because different data in the same service has different needs, mirroring Cassandra's CL.ONE/QUORUM/ALL, Cosmos DB's named tiers and DynamoDB's per-call ConsistentRead.

## Key takeaways

- Choose consistency per request, not per cluster: a ledger write needs strong, a "last seen" timestamp can be eventual.
- Eventual: ack locally, replicate in the background, read any node; fits counters, presence and analytics events.
- Bounded staleness: the client states a maximum age (e.g. 500 ms); the node answers if fresh enough, otherwise seeks a fresher replica and reports honestly if it missed the bound. Often the right default because staleness is capped and documented.
- Session: the client carries a token (vector-clock snapshot) from its last write; a node answers only once it has caught up, giving read-your-writes and monotonic reads without global coordination.
- Strong: query all replicas, compare vector clocks and return the causally dominant version; surface genuinely concurrent writes as conflicts instead of silently picking one.

## Links

- [Day 192: Tunable Consistency Levels — Let the Caller Choose the Trade-Off](https://sdcourse.substack.com/p/day-192-tunable-consistency-levels) — The lesson itself, which has no outbound links; the free preview defines the eventual, bounded staleness, session and strong levels, and the build steps, dashboard and code are for paid subscribers.

## Packages and tools

- [Apache Cassandra](https://cassandra.apache.org) — Cited for per-query consistency levels such as ONE, QUORUM and ALL · area: databases-orms
- [Azure Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/) — Cited for its five named consistency tiers · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Cited for its per-call ConsistentRead flag · area: databases-orms

## Worth learning next

- DynamoDB ConsistentRead and PostgreSQL read replicas: implementing read-your-writes in a Node.js service (route to primary after a write, or LSN tokens).
- Cassandra quorum math (R + W > N) and its latency cost.
- Vector clocks versus hybrid logical clocks.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-192-tunable-consistency-levels
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2170970d1e239c)
