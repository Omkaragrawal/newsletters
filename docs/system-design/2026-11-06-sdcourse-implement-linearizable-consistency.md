---
title: "Day 188: Implement Linearizable Consistency"
source: "System Design Course"
date: 2026-11-06
topic: system-design
tags: [consistency, quorum, leader-election, leases, distributed-systems]
link: "https://sdcourse.substack.com/p/day-188-implement-linearizable-consistency"
gmail_thread: "1a1ae67a67c45fae"
---

## Summary

A hands-on lesson that adds linearizable consistency to a 5-node cluster: a leader assigns a gap-free sequence number to every write, writes commit only after a majority stores them durably, and reads use the read-index protocol so a partitioned old leader can never serve stale data. A concurrent-history checker verifies that real-time order and observed order never disagree. It also explains where linearizability is worth its cost in a log-processing system (metadata, locks, leases) and where eventual consistency is fine (raw log ingestion).

## Key takeaways

- Linearizability: if operation A completes before B starts in wall-clock time, B must see A's effect, and the system behaves as if there were one copy of the data.
- Quorum writes alone are not enough; a silently partitioned leader can keep answering reads from stale state.
- Read-index: before serving a read, the leader confirms it still has a majority via a heartbeat round; if it cannot, it refuses (503) rather than return a wrong answer.
- All three pieces are required: total ordering defines "latest", quorum commit prevents losing acknowledged writes, read-index prevents stale reads.
- Use the strong guarantee only where decisions depend on it (partition ownership, leader assignment, distributed locks, lease grants); keep high-volume ingestion eventually consistent.
- Lease-based reads (as in etcd's lease read mode) skip the per-read heartbeat while a leader lease is valid; set the lease well under the election timeout because it depends on loosely synchronised clocks.
- Followers redirect writes and refuse direct reads (HTTP 421 with a leader hint), and pre-vote keeps a healed node from forcing a disruptive election.

## Links

- [course-p: day188_linearizable_consistency (GitHub)](https://github.com/sysdr/course-p/tree/main/day188/day188_linearizable_consistency) — The course's source folder for this lesson: the five-node cluster, start, stop and demo scripts, Docker Compose setup and the 13 end-to-end tests described in the post. (not read: failed)

## Packages and tools

- [uvicorn](https://www.uvicorn.org/) — ASGI server that runs each of the five nodes as a separate process in local mode. · area: web-frameworks
- [Docker Compose](https://docs.docker.com/compose/) — Default way the start script runs the five nodes plus a load generator, with local processes as the fallback. · area: devops-infra
- [pytest](https://pytest.org/) — Runs the 13 end-to-end tests, each against its own five-node cluster on separate ports. · area: testing
- [SQLite](https://www.sqlite.org/) — Durable WAL-mode log on each node; a write commits once a majority has it stored. · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Its transactional API is cited as an example of offering linearizable reads. · area: databases-orms
- [CockroachDB](https://github.com/cockroachdb/cockroach) — Cited for offering linearizable reads at its default isolation level. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Its default LOCAL_QUORUM is the counter-example that is not linearizable. · area: databases-orms
- [etcd](https://etcd.io/) — Raft-based store whose lease-based read mode is the model for the lesson's assignment. · area: devops-infra
- [Google Cloud Spanner](https://cloud.google.com/spanner) — Uses TrueTime-based leases, the large-scale version of the same leader-lease idea. · area: databases-orms

## Worth learning next

- How etcd (used by Kubernetes) implements ReadIndex vs lease-based reads.
- Kafka's KRaft controller quorum and how it keeps metadata strongly consistent.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-188-implement-linearizable-consistency
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ae67a67c45fae)
