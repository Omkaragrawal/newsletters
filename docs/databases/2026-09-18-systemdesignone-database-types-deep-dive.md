---
title: "Database Types - A Deep Dive"
source: "System Design One (Neo Kim)"
date: 2026-09-18
topic: databases
tags: [databases, nosql, data-modeling, key-value-store, time-series]
link: "https://newsletter.systemdesign.one/p/types-of-databases-and-when-to-use-them"
gmail_thread: "1a0b0a915f347342"
---

## Summary

A tour of sixteen database types (relational, document, key-value, wide-column, graph, time-series, geospatial, vector, search, in-memory, distributed SQL, embedded, columnar, lakehouse, object storage and ledger), each with how it works, an analogy, trade-offs and when to use it. The free email covers the first six; the rest are for paid members (free preview only).

## Key takeaways

- Relational databases give joins, constraints and ACID transactions for free, but schema changes on large tables can lock them and single-node write throughput caps out; PostgreSQL extensions add geospatial and vector search to the same engine.
- Document stores suit records that vary and are read whole (catalogues, profiles, event payloads), but duplicated facts drift and malformed records slip in, so validate the schema in the database.
- Key-value stores (Redis, DynamoDB) give one-hop reads and linear scaling, but anything not by key is a full scan and a hot key overloads one node; design the key naming scheme before writing code.
- Wide-column stores (Cassandra, HBase) route by partition key and sort by clustering key; model every query first, because a new question usually means a new table, and tombstones need compaction.
- Graph databases make each hop a pointer follow, so depth stops costing more than it would with self-joins, but partitioning a graph across machines is hard; use one when the connections are the product (fraud rings, permissions, recommendations).
- Time-series databases append to the latest chunk, compress similar neighbouring points and apply retention and downsampling; keep tag values few and bounded, because a per-user tag explodes the index.

## Links

- [Database Types - A Deep Dive](https://newsletter.systemdesign.one/p/types-of-databases-and-when-to-use-them) — The full guide to all sixteen types; the geospatial section onward is for paid members. (not read: from issue text)

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database with extensions for geography and vector search. · area: databases-orms
- [MongoDB](https://www.mongodb.com/) — Document database with multi-document transactions. · area: databases-orms
- [Redis](https://redis.io/) — In-memory key-value store with TTLs. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column store for high write volumes. · area: databases-orms
- [Neo4j](https://neo4j.com/) — Graph database queried with Cypher. · area: databases-orms
- [TimescaleDB](https://www.timescale.com/) — Time-series extension for Postgres. · area: databases-orms
- [InfluxDB](https://www.influxdata.com/) — Time-series database. · area: databases-orms
- [Prometheus](https://prometheus.io/) — Metrics time-series database and monitoring system. · area: observability

## Worth learning next

- Partition and sort key design in DynamoDB for known access patterns
- Postgres JSONB versus a document store for variable-shape records
- Metric label cardinality limits in Prometheus

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/types-of-databases-and-when-to-use-them
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b0a915f347342)
