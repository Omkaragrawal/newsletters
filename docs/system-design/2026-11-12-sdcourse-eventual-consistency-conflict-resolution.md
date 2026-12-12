---
title: "Day 190: Eventual Consistency With Conflict Resolution"
source: "Hands On System Design (sdcourse)"
date: 2026-11-12
topic: system-design
tags: [eventual-consistency, vector-clocks, gossip, conflict-resolution, distributed-systems]
link: "https://sdcourse.substack.com/p/day-190-eventual-consistency-with"
gmail_thread: "1a1cee1ef217d803"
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

## Links

- [day190_eventual_consistency_project (GitHub)](https://github.com/sysdr/course-p/tree/main/day190/day190_eventual_consistency_project) — The lesson's code: a 5-node FastAPI key-value cluster with vector clocks, gossip and SQLite in WAL mode, started with a start script (Docker if present, otherwise local), with a dashboard, a concurrent-write demo script and tests. (not read: failed)
- [Working Code Demo (YouTube)](https://www.youtube.com/watch?v=DK6stEsSlyY) — The embedded video walkthrough of the running cluster; the article gives no written description of it. (not read: failed)
- [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) — The 2007 SOSP paper behind the lesson's shopping-cart example: Dynamo stays writable during failures by versioning objects with vector clocks and leaving divergent versions for the application to merge, so cart additions survive even though deleted items can come back.

## Packages and tools

- [FastAPI](https://github.com/fastapi/fastapi) — Python web framework that serves each node's API and the dashboard · area: web-frameworks
- [SQLite](https://www.sqlite.org) — Embedded database used in WAL mode as each node's local store, including the conflicts log · area: databases-orms
- [Docker](https://www.docker.com) — Optional way to start the five-node cluster · area: devops-infra
- [Docker Compose](https://docs.docker.com/compose/) — Runs the multi-node demo cluster as containers · area: devops-infra
- [curl](https://curl.se) — Used to send test writes and reads to nodes · area: cli-terminal
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Cited as a managed store whose default reads are eventually consistent · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org) — Cited as a leaderless store that resolves conflicts with last-write-wins timestamps · area: databases-orms
- [Riak KV](https://github.com/basho/riak) — Cited as a Dynamo-style store that can keep sibling versions for client-side merge · area: databases-orms

## Worth learning next

- DynamoDB and Cassandra consistency settings (eventual vs strong reads, tunable quorum) for backend services.
- CRDTs for mergeable state such as counters and sets.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-190-eventual-consistency-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1cee1ef217d803)
