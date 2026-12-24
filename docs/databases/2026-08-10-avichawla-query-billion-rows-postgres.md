---
title: "How to Query Billion+ Rows on Postgres Without the Overhead"
source: "Daily Dose of Data Science"
date: 2026-08-10
topic: databases
tags: [postgres, time-series, kv-cache, prompt-caching, llm-inference]
link: "https://blog.dailydoseofds.com/p/how-to-query-billion-rows-on-postgres"
gmail_thread: "19febf0a43a990c5"
---

## Summary

A two-part issue. The first (sponsored by Tiger Data) walks through why plain Postgres struggles with time-series tables in the billions of rows, using Cloudflare's move to TimescaleDB as the example, and shows a demo where Claude Code builds an earthquake dashboard on a managed TimescaleDB through an MCP server. The second part explains an NVIDIA paper that converts one model's KV cache into the format another model of the same family expects, so a routed request can skip prefill on the new model.

## Key takeaways

- Plain Postgres handles time-series data until long time-window queries over billions of rows become the bottleneck; the DIY fix (cron-made child partitions plus cron-refreshed aggregate tables) turns into a system you maintain forever, and every schema change touches the cron logic.
- TimescaleDB hypertables partition by time automatically, so a query only scans the chunks inside its time window; continuous aggregates refresh rollups incrementally in the background instead of cron jobs. Cloudflare reported 5x to 35x faster queries and up to 33x compression on 0.5 to 1 billion row datasets.
- Cloudflare picked a Postgres extension over ClickHouse because ClickHouse needed a separate ingestion pipeline and it kept analytics next to their config data in one database.
- Prompt caching bills a cached prefix at about 10% of the input rate, but the cache only works on the model that made it, so routing a conversation to another model throws away the paid-for prefill.
- NVIDIA's mapper is closed form (per-head ridge regression, no training): for each target layer it combines the top 8 best-predicting source layers, strips RoPE before fitting and reapplies it after. It keeps 73% to 98% of standalone accuracy on 4 of 6 same-family pairs and runs 2.7x to 25x faster than re-prefilling.
- Limits: only same-family pairs with matching KV head count and head size, dense full attention only; cross-family transfer is future work.

## Links

- [How TimescaleDB helped us scale analytics and reporting](https://blog.cloudflare.com/timescaledb-art/) — Cloudflare tested vanilla Postgres and then TimescaleDB on production dashboard queries over 500M to 1B rows for its Zero Trust and Digital Experience Monitoring analytics; it chose TimescaleDB for automated partitioning and pre-aggregation in the same database as its config data, with 5x to 35x speedups and up to 33x compression.
- [Prompt Caching in LLMs!](https://www.dailydoseofds.com/p/prompt-caching-in-llms/) — Explains how providers store the computed state of a stable prompt prefix (system prompt, tools, project context) and reuse it at a discount, using Claude Code's 92% cache hit rate and 81% cost cut as a case study, with rules for keeping prefixes stable.
- [Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse](https://arxiv.org/abs/2608.03893) — The paper behind the second section: a per-head ridge regression mapper fit on 500 sequences, with top-k source layer selection and RoPE removal, keeping 73% to 98% accuracy on four of six pairs; an MLP variant recovers part of the gap on the two pairs that fail.
- [Why RAG Latency Is a Prefill Problem, Not a Retrieval Problem](https://www.dailydoseofds.com/building-rag-systems-course-part-12-with-implementation/) — Part 12 of their RAG course: most RAG latency is the model reading retrieved context, and prefix caching helps little when chunks change or reorder; the cache-reuse fixes are in the paid part. (not read: paywall)

## Packages and tools

- [TimescaleDB](https://github.com/timescale/timescaledb) — Postgres extension for time-series data with hypertables (automatic time partitioning), continuous aggregates and compression. · area: databases-orms
- [Tiger CLI](https://github.com/timescale/tiger-cli) — CLI for Tiger Cloud (managed TimescaleDB) that also runs as an MCP server so coding agents can provision databases and run SQL. · area: ai-llm
- [ClickHouse](https://github.com/ClickHouse/ClickHouse) — Columnar OLAP database Cloudflare evaluated and rejected for this workload because of its ingestion pipeline needs. · area: databases-orms
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, used to build the demo dashboard through the Tiger MCP server. · area: ai-llm
- [Three.js](https://www.npmjs.com/package/three) — 3D library used for the globe in the demo. · area: frontend-ui

## Worth learning next

- Postgres native declarative partitioning and how TimescaleDB chunks and continuous aggregates build on it.
- Prefill vs decode cost in LLM serving, and how to keep prompt prefixes byte-stable for cache hits.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-query-billion-rows-on-postgres
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19febf0a43a990c5)
