---
title: "Edge SQL: Querying the Planet's Growing Data Gravity"
source: "The Backend Developers"
date: 2026-12-07
topic: databases
tags: [edge-computing, sqlite, replication, consistency, data-residency]
link: "https://thebackenddevelopers.substack.com/p/edge-sql-querying-the-planets-growing"
gmail_thread: "1a251a86f82c55bc"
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
- Correction: the post pitches Fly.io + LiteFS as a way to keep Postgres near users, but LiteFS is a distributed filesystem that replicates SQLite databases, as the cited comparison pages describe.

## Links

### References & Citations

- [The Power of Small: Edge AI Predictions for 2026 (Dell)](https://www.dell.com/en-us/blog/the-power-of-small-edge-ai-predictions-for-2026) — A Dell blog post predicting that edge AI in 2026 moves to small task-specific models, mini data centers near the data, computer vision and agentic systems, with focused, ROI-driven projects; it also promotes Dell's own edge platform.
- [What is Data Gravity? (AtScale)](https://www.atscale.com/glossary/data-gravity/) — A glossary entry defining data gravity as large datasets pulling applications, analytics and AI toward them because moving data is slow and costly, and pitching a semantic layer so data can stay where it lives.
- [Data Gravity & Inversion of Infrastructure (PodTech Data Center)](https://podtechdatacenter.com/data-gravity-infrastructure-inversion/) — Argues that compute should move to where data is produced, using modular on-site data centers to cut latency, bandwidth and compliance risk, with the central cloud kept for long-term storage and trend analysis.
- [Data Gravity for SMBs: How Location Impacts Cloud Architecture (BizTech)](https://biztechmagazine.com/article/2026/03/data-gravity-smbs-how-location-impacts-cloud-architecture-perfcon) — Warns small businesses that unplanned data location brings egress fees, latency and complexity, and advises keeping apps and data in the same region, avoiding multicloud without a reason, and using edge computing for distributed sites.
- [SOFIA: A Neuro-Symbolic Edge Intelligence Framework (ResearchGate)](https://www.researchgate.net/publication/417397208_SOFIA_A_Neuro-Symbolic_Edge_Intelligence_Framework_for_Sustainable_Explainable_and_Sovereign_AI_Based_on_Edge-Cloud_Continuum_Data_Gravity_and_Knowledge_Gravity_Principles) — A late-2026 preprint position paper proposing SOFIA, a framework that mixes edge computing, neuro-symbolic AI, knowledge graphs and built-in governance, and introducing "knowledge gravity": moving ontologies, policies and rules to where decisions happen; the authors note it has not yet been tested in practice.
- [Edge or Core Computing? It's Time to Rethink the Question (Hitachi Vantara)](https://www.hitachivantara.com/thearray/en-us/op-ed/edge-or-core-computing) — A 2025 Hitachi Vantara op-ed arguing that edge versus core is a false choice: it traces IT's swings between centralising and decentralising, explains how data gravity pulls data back to the core, and recommends a hybrid design that starts from business use cases, data mapping and strong governance.
- [Understanding Data Gravity and Proximity in Hybrid Cloud (LinkedIn)](https://www.linkedin.com/pulse/understanding-data-gravity-proximity-hybrid-cloud-why-gouyonnet-yhsqc) — Listed as background on how data gravity shapes where hybrid cloud workloads run. (summary from the article)
- [Predictively controlling the computing continuum (ScienceDirect)](https://www.sciencedirect.com/science/article/pii/S1383762126000706) — A research article listed as background for moving compute across the device, edge and cloud continuum, which the post's trend predictions lean on. (summary from the article)
- [Turso vs Cloudflare D1: Edge SQLite Compared (DevOpsNess)](https://www.devopsness.com/blog/turso-vs-cloudflare-d1-edge-sqlite) — Compares the two on architecture, write latency, pricing and lock-in, noting both send writes to a single primary, and recommends D1 for Workers apps and Turso for local-file reads, per-tenant databases or portability.
- [Cloudflare D1 vs Turso vs LibSQL (PikVue)](https://pikvue.com/cloudflare-d1-vs-turso-vs-libsql-2026-serverless-sqlite-databases-for-edge-apps/) — A 2026 comparison of replication, write throughput, latency and pricing that picks Turso for most edge apps, D1 for Cloudflare-native projects and self-hosted libSQL for open-source control.
- [libSQL vs Turso: the fork, the company, the platform (Layerbase)](https://layerbase.com/blog/libsql-vs-turso) — Untangles the names: libSQL is the MIT-licensed SQLite fork, Turso is the company, its managed cloud and a separate pre-1.0 Rust rewrite of SQLite; written by a vendor that hosts libSQL.
- [Edge Databases Compared in 2026: Turso vs Cloudflare D1 vs Neon (Suparbase)](https://suparbase.com/blog/edge-databases-comparison-2026) — A comparison the article draws on for placing Neon next to the SQLite-based edge options. (not read: failed)
- [Turso vs Cloudflare D1 vs Fly LiteFS (Cloud Database Hosting)](https://clouddatabasehosting.com/blog/turso-vs-cloudflare-d1-vs-fly-litefs) — Compares three SQLite edge options on free storage, lock-in and trade-offs, describing LiteFS as a distributed filesystem that replicates SQLite on a Fly volume.
- [Turso vs Cloudflare D1 (2026): Which Database Fits?](https://gautamkhorana.com/serverless-databases/compare/turso-vs-cloudflare-d1/) — A consultant's scorecard that favours D1 for Workers apps and tight budgets and Turso for portability and multi-region replication.
- [Turso vs Cloudflare (2026): Edge SQLite + Edge Platform Stack (BuildMVPFast)](https://www.buildmvpfast.com/compare/turso-vs-cloudflare) — Weighs Turso against Cloudflare's whole platform (Workers, D1, KV, R2) and concludes that combining them is powerful but adds complexity, while D1 alone suits most apps.

## Packages and tools

- [Cloudflare D1](https://developers.cloudflare.com/d1/) — SQLite-compatible database bound to Workers, with automatic backups and regional placement but no public SQL endpoint · area: databases-orms
- [Cloudflare Workers](https://developers.cloudflare.com/workers/) — Edge serverless runtime; external clients reach D1 through a Worker acting as a REST proxy · area: devops-infra
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) — Cloudflare's AI request gateway, named as part of an all-Cloudflare backend · area: ai-llm
- [Turso](https://turso.tech/) — Managed multi-region edge database on libSQL with direct libsql:// connections and SDKs for Python, Node.js, Rust and Go · area: databases-orms
- [libSQL](https://github.com/tursodatabase/libsql) — Open-source fork of SQLite that Turso is built on · area: databases-orms
- [libsql-experimental](https://pypi.org/project/libsql-experimental/) — Python client used in the Turso example to read from the nearest replica, write to the primary and sync · area: databases-orms
- [SQLite](https://sqlite.org/) — Embedded SQL engine underneath both D1 and Turso · area: databases-orms
- [Neon](https://neon.com/) — Serverless Postgres with branching, scale to zero and read replicas, suggested for edge-adjacent workloads · area: databases-orms
- [Fly.io](https://fly.io/) — App platform with a global network where LiteFS runs · area: devops-infra
- [LiteFS](https://github.com/superfly/litefs) — Distributed filesystem that replicates SQLite databases across Fly.io nodes · area: databases-orms
- [Amazon Aurora DSQL](https://aws.amazon.com/rds/aurora/dsql/) — AWS distributed SQL engine for multi-region reads and writes without a single primary · area: databases-orms
- [hono](https://www.npmjs.com/package/hono) — Small web framework named as a common way to build on Workers · area: web-frameworks
- [requests](https://pypi.org/project/requests/) — Python HTTP client used to call the D1 Worker proxy · area: http-networking
- [pandas](https://pandas.pydata.org/) — Data analysis library; the post notes data scientists querying production from pandas favour Turso's direct SDK · area: utilities

## Worth learning next

- Read-your-writes and monotonic-read guarantees and how to provide them with replicas.
- Aurora DSQL and Aurora Global Database vs DynamoDB global tables for multi-region AWS designs.
- CRDT basics for conflict-free merges.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/edge-sql-querying-the-planets-growing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a251a86f82c55bc)
