---
title: "Dynamo Architecture: The Origin of Non-Relational Databases"
source: "System Design From Scratch"
date: 2026-12-27
topic: databases
tags: [dynamo, consistent-hashing, eventual-consistency, distributed-systems, paper-review]
link: "https://systemdesignfromscratch.org/p/dynamo-architecture-the-origin-of"
gmail_thread: "1a2b7b22d9a0d484"
---

## Summary

A walk through Amazon's Dynamo paper (not DynamoDB, which the author says is a different architecture and a future post). It starts from why Amazon left relational databases for many services (key-only access, no need for ACID, expensive hardware and admins), then covers the design choices: availability over consistency, leaderless symmetric nodes, zero-hop routing, consistent hashing with virtual nodes, replication to N successors, immutable versions with vector clocks, sloppy quorum with hinted handoff, Merkle-tree anti-entropy, gossip membership with seed nodes, and the Java implementation with pluggable storage engines.

## Key takeaways

- Dynamo picks availability over consistency under CAP and never rejects writes (the shopping cart must not lose an add); conflicts are resolved at read time, either by the application's own logic or by the database with last-write-wins.
- The API is just `get(key)` and `put(key, context, object)`; the key is MD5-hashed to a 128-bit position on a consistent-hashing ring, and `get` may return several conflicting versions plus a context for the client to reconcile.
- Virtual nodes give each physical node several ring positions, spreading load evenly when nodes join or leave and letting bigger machines take more ranges (heterogeneity).
- Each key's coordinator (first of the top N in its preference list) stores it and replicates to the next N−1 distinct physical nodes clockwise; the preference list holds more than N nodes to survive failures.
- Every put creates a new immutable version; vector clocks track causality, and their growth is capped by having writes coordinated by preference-list nodes and dropping the oldest entries past a threshold.
- Sloppy quorum plus hinted handoff keeps writes durable through transient failures (write to a stand-in node, hand data back when the owner returns); Merkle trees let replicas find differences by comparing hashes subtree by subtree instead of shipping whole replicas.
- Routing either goes through a load balancer to any node (no client code) or uses a partition-aware client library that goes straight to the coordinator for lower latency. Membership spreads by gossip, with seed nodes preventing logical partitions; permanent ring changes were made by an administrator.

## Links

- Dynamo: Amazon's Highly Available Key-value Store (the paper) — The 2007 Amazon paper the article is based on. (not read: from issue text; redirect-only link)

## Packages and tools

- [Berkeley DB](https://www.oracle.com/database/technologies/related/berkeleydb.html) — Embedded transactional store, one of Dynamo's pluggable local persistence engines. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Another local persistence engine Dynamo used for some workloads. · area: databases-orms

## Worth learning next

- Compare Dynamo's design with DynamoDB's (leader-based Paxos replication per partition) and with Cassandra, which kept the Dynamo ring.
- Vector clocks versus last-write-wins versus CRDTs for conflict resolution.
- Merkle-tree anti-entropy and hinted handoff as used in Cassandra's repair process.

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/dynamo-architecture-the-origin-of
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b7b22d9a0d484)
