---
title: "Relational DBs vs FalkorDB"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-03-21
topic: databases
tags: [graph-database, graph-data, sql, query-performance]
link: "https://blog.dailydoseofds.com/p/relational-dbs-vs-falkordb"
gmail_thread: "19d0c948f8970ca7"
---

## Summary

A short visual comparison of multi-hop relationship queries in SQL and in a graph
database. Questions like "all accounts within 3 hops of a suspicious transaction" or
"link customer records that share emails or phones" need one self-join (or one level
of a recursive CTE) per hop, so by 5 to 6 hops the SQL is unreadable and slow. Graph
databases express the same thing as a short Cypher pattern. The issue then contrasts
pointer-chasing graph engines with FalkorDB, which stores the graph as sparse matrices
and runs each hop as a GraphBLAS matrix operation, and points to its Snowflake Native
App. (The post is a FalkorDB feature; treat the performance claims as vendor claims.)

## Key takeaways

- Relational databases handle relationships but not depth: every extra hop is another self-join, so latency and query complexity grow with traversal depth (fine at 1 to 2 hops, painful at 5 to 6).
- Most graph databases traverse by following a pointer per hop, so latency still compounds on deep queries.
- FalkorDB models hops as sparse matrix multiplications (GraphBLAS), which gives better cache behaviour and lets work across a hop run in parallel; it claims sub-millisecond deep multi-hop queries.
- It speaks openCypher, so Neo4j-style queries carry over unchanged.
- Snowflake users can bind tables to a graph through FalkorDB's Native App and get Cypher results back as worksheet rows.

## Links

- [FalkorDB on GitHub](https://github.com/FalkorDB/FalkorDB) — The engine's repo: a graph database that keeps graphs as sparse adjacency matrices, runs traversals with GraphBLAS linear algebra and speaks openCypher.
- [FalkorDB graph database on Snowflake Marketplace](https://app.snowflake.com/marketplace/listing/GZT1Z2XCTHL/falkordb-falkordb-graph-database) — Native App listing that loads Snowflake tables into a graph and queries them with Cypher from a worksheet. (not read: fetch limit)

## Packages and tools

- [FalkorDB](https://github.com/FalkorDB/FalkorDB) — Graph database built on GraphBLAS sparse-matrix operations, openCypher query language. · area: databases-orms
- [GraphBLAS](https://graphblas.org) — Standard for expressing graph algorithms as sparse linear algebra; the engine under FalkorDB. · area: databases-orms
- [Snowflake](https://www.snowflake.com) — Cloud data warehouse; FalkorDB ships as a Native App inside it. · area: databases-orms

## Worth learning next

- Recursive CTEs in PostgreSQL and where they break down for deep traversals.
- When a graph store beats relational modelling for fraud, identity resolution and recommendation queries.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/relational-dbs-vs-falkordb
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0c948f8970ca7)
