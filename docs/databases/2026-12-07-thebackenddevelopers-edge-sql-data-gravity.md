---
title: "Edge SQL: Querying the Planet's Growing Data Gravity"
source: "The Backend Developers"
date: 2026-12-07
topic: databases
tags: [edge-computing, sqlite, replication, consistency, data-residency]
link: "https://thebackenddevelopers.substack.com/p/edge-sql-querying-the-planets-growing"
---

## Summary

Argues that as data is generated at the periphery, compute and read replicas are moving to the edge, and surveys "edge SQL" databases. It explains the local-reads, global-writes model, compares Cloudflare D1's tight Workers integration with Turso's standalone libSQL service, and covers the two hard problems: write conflicts and data sovereignty.

## Key takeaways

- Most edge databases are primary-replica: reads hit the nearest replica (eventual or monotonic consistency), writes route to a single primary for strong consistency at the cost of cross-region latency.
- Works well for read-heavy workloads (catalogs, feeds); write-heavy collaborative or real-time apps struggle.
- Cloudflare D1: SQLite-compatible and native inside Workers, but no public SQL endpoint, so external services need a Worker-based REST proxy (lock-in trade-off).
- Turso (libSQL): direct `libsql://` connections from any runtime including Node.js, 30+ regions, open-source core, but you own more connectivity and replication operations.
- Write conflicts are handled with a single primary, or with CRDTs and event sourcing where each replica owns a key namespace; global invariants like balances still need a central leader.
- Data residency (GDPR) needs policy-aware, geo-fenced replication so restricted tables or columns never leave a region.
- Other options mentioned: Neon (serverless Postgres with read replicas), Fly.io + LiteFS, AWS Aurora DSQL. Start with one read-heavy table before chasing multi-region writes.

## Worth learning next

- Read-your-writes and monotonic-read guarantees and how to provide them with replicas.
- Aurora DSQL and Aurora Global Database vs DynamoDB global tables for multi-region AWS designs.
- CRDT basics for conflict-free merges.
