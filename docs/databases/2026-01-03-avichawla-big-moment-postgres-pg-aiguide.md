---
title: "Big moment for Postgres!"
source: "Daily Dose of Data Science"
date: 2026-01-03
topic: databases
tags: [postgres, mcp, ai-coding-agents, indexing, deepseek, transformers]
link: "https://blog.dailydoseofds.com/p/big-moment-for-postgres"
gmail_thread: "19b80b04c02e578c"
---

## Summary

The issue argues that AI coding tools write dated Postgres because they learned SQL from old tutorials and Stack Overflow answers, and shows a fix: give the agent version-aware Postgres documentation and curated best-practice skills at inference time through Tiger Data's open-source pg-aiguide MCP server. An A/B run with Claude Code generating an e-commerce schema with and without the server produced a much richer schema with the server on. A second item explains DeepSeek's mHC paper, which keeps multi-stream residual "hyper-connections" stable by forcing their mixing matrices to be doubly stochastic with the Sinkhorn-Knopp algorithm.

## Key takeaways

- Feeding a coding agent version-aware Postgres docs plus opinionated schema skills (via MCP) changed its output a lot: the assisted schema had 420% more indexes, 235% more constraints, 60% more tables and 11 triggers/functions than the unassisted one.
- Typical gaps in LLM-written Postgres: no `GENERATED ALWAYS AS IDENTITY` (PG10+), no expression or partial indexes, no `NULLS NOT DISTINCT` (PG15), missing `CHECK` constraints and foreign keys, vague names — worth a review checklist for any AI-generated migration.
- The general pattern: when a model's training data is stale for a tool, retrieve current docs at inference time instead of hoping the model knows the latest version.
- Hyper-connections widen the residual stream into several mixed lanes, but unconstrained mixing compounds across layers (5% gain per layer becomes about 18x over 60 layers; the paper saw about 3000x and training collapse).
- mHC projects the mixing matrices onto doubly stochastic matrices (non-negative, rows and columns sum to 1), which conserves signal across streams: amplification drops to about 1.6x for about 6.7% extra training time.

## Links

- [pg-aiguide](https://github.com/timescale/pg-aiguide) — Tiger Data's Apache-2.0 MCP server and Claude plugin: semantic search over the PostgreSQL, TimescaleDB and PostGIS manuals plus curated skills for schema design, indexing and constraints; works with Claude Code, Cursor, Codex, Gemini CLI, VS Code and other agents.
- [mHC: Manifold-Constrained Hyper-Connections](https://www.alphaxiv.org/abs/2512.24880) — DeepSeek constrains hyper-connection mixing matrices to the doubly stochastic manifold using about 20 Sinkhorn-Knopp iterations; on a 27B model the composite gain stays near 1.6 versus about 3,000 for plain hyper-connections, loss ends 0.021 lower, and overhead is 6.7% at four streams.

## Packages and tools

- [pg-aiguide](https://github.com/timescale/pg-aiguide) — MCP server that gives coding agents version-aware Postgres docs and best-practice skills · area: ai-llm
- [PostgreSQL](https://www.postgresql.org/) — Relational database whose modern features (identity columns, partial indexes, NULLS NOT DISTINCT) agents tend to miss · area: databases-orms
- [Claude Code](https://www.anthropic.com/claude-code) — Agentic coding CLI used for the with/without-MCP schema experiment · area: ai-llm

## Worth learning next

- Postgres features from PG10 to PG17 that matter for schema design (identity columns, partial and expression indexes, `NULLS NOT DISTINCT`, generated columns).
- Adding an MCP docs server to your own Node.js/Postgres coding-agent setup and reviewing AI-written migrations against a checklist.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/big-moment-for-postgres
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b80b04c02e578c)
