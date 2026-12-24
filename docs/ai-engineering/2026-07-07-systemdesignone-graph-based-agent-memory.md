---
title: "How to use AI agents better than 99% of people"
source: "System Design One (Neo Kim)"
date: 2026-07-07
topic: ai-engineering
tags: [agent-memory, knowledge-graphs, object-storage, atomic-commits, hybrid-search, multi-agent]
link: "https://newsletter.systemdesign.one/p/graph-based-agent-memory"
gmail_thread: "19f3c5dca7c13de9"
---

## Summary

Issue #160, a sponsored deep dive using Omnigraph as the case study, on shared memory for many AI agents. Shared folders and vector databases fail because they hold no types or relationships and can't coordinate concurrent writers, so one agent's mistake becomes everyone's context. The post explains a typed graph with a shared schema stored on S3, atomic multi-store commits through an immutable-versions-plus-manifest design with compare-and-swap, Git-style branches and approved merges for agent writes, engine-level authorization with Cedar, commit history as the audit trail, and one query that fuses graph traversal, BM25 and vector search with Reciprocal Rank Fusion. It ends with when graph memory is the wrong tool.

## Key takeaways

- Atomic writes on object storage without transactions: write new immutable versions of every touched store first (invisible to readers), then publish them with one write to a small manifest that holds the live version pointer for each store; a crash before the manifest write leaves only orphaned files. Iceberg and Delta Lake use the same pattern.
- Guard the manifest swap with compare-and-swap on the versions the writer read; if any store moved on, reject the commit and retry from the latest state, so no writer overwrites changes it never saw.
- CAS stops conflicting writes, not wrong ones: agents write to their own copy-on-write branch, and a merge into main needs approval (a human or a policy rule); an agent never approves its own change.
- Merges keep non-overlapping changes, report same-field conflicts explicitly (node, field, both values), and catch graph-specific conflicts such as an edge added to a node another branch deleted.
- Define the schema before agents write: without shared node and edge types, "deploy", "deployment" and "release" become three nodes and queries return silently incomplete answers.
- Enforce authorization inside the engine, not at the HTTP layer, so CLI and SDK paths can't bypass it; derive identity from the token, never from claims in the request. Today it is branch-level, not field-level.
- Build graph, full-text and vector indexes from one copy of the data so they can't drift, and combine their rankings with Reciprocal Rank Fusion rather than averaging incomparable scores.
- Not for low-latency, high-write workloads: object-storage writes take tens to hundreds of milliseconds, so payments, counters and session state belong in a transactional database; a single-writer app may only need Neo4j or a vector DB.

## Links

### References

- [Omnigraph](https://github.com/ModernRelay/omnigraph) — ModernRelay's open-source (MIT) typed graph engine for shared agent memory, built on Lance, Arrow and DataFusion with state in object storage; the post's case study and sponsor. (not read: fetch limit)
- [Apache Iceberg table spec](https://iceberg.apache.org/spec/) — Open table format that commits new data files invisibly and publishes them through a single metadata update. (not read: fetch limit)
- [Delta Lake protocol](https://github.com/delta-io/delta/blob/master/PROTOCOL.md) — Transaction-log protocol giving atomic commits on object storage. (not read: fetch limit)
- [Dolt: Git for data](https://www.dolthub.com) — SQL database with Git-style branching and merging. (not read: fetch limit)
- [lakeFS](https://lakefs.io/) — Branch, commit and merge for data lakes on object storage. (not read: fetch limit)
- [Cedar policy language](https://www.cedarpolicy.com) — AWS's open policy language, used for Omnigraph's who-can-do-what rules. (not read: fetch limit)
- [Lance columnar format](https://github.com/lancedb/lance) — Open columnar file format Omnigraph uses for its versioned stores. (not read: fetch limit)

## Packages and tools

- [Omnigraph](https://github.com/ModernRelay/omnigraph) — Typed, branchable graph memory for many agents on S3, GCS or R2; reachable over HTTP, CLI, SDK or an MCP server. · area: ai-llm
- [Lance](https://github.com/lancedb/lance) — Columnar data format with versioning, used for graph stores. · area: databases-orms
- [Apache Arrow](https://arrow.apache.org/) — In-memory columnar format under Omnigraph. · area: databases-orms
- [Apache DataFusion](https://datafusion.apache.org/) — Query engine Omnigraph builds on. · area: databases-orms
- [Cedar](https://www.cedarpolicy.com) — Authorization policy language. · area: security
- [Apache Iceberg](https://iceberg.apache.org/) — Table format with manifest-based atomic commits. · area: databases-orms
- [Delta Lake](https://delta.io/) — Table format with a transaction log on object storage. · area: databases-orms
- [Dolt](https://www.dolthub.com) — Versioned SQL database. · area: databases-orms
- [lakeFS](https://lakefs.io/) — Data version control for object storage. · area: devops-infra
- [Neo4j](https://neo4j.com/) — Traditional graph database, a better fit for one writer and one app. · area: databases-orms

## Worth learning next

- Implement the manifest-plus-CAS commit pattern on S3 in Node.js (conditional writes with `If-Match`) to make multi-object updates atomic.
- Try Reciprocal Rank Fusion to merge Postgres full-text and pgvector results in a RAG service.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/graph-based-agent-memory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f3c5dca7c13de9)
