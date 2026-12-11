---
title: "How Datadog Cut a Metrics Query From 420ms to 42ms"
source: "Hungry Minds"
date: 2026-12-07
topic: databases
tags: [query-engines, distributed-systems, postgres, observability]
link: "https://hungrymindsdev.substack.com/p/how-datadog-cut-a-metrics-query-from"
---

## Summary

A weekly engineering digest led by Datadog's work on distributing large metrics queries with Apache DataFusion. Other items include common Postgres mistakes, Marc Brooker on building correct systems software, Shopify's Black Friday traffic peak, Uber's automated stale-feature-flag cleanup, Next.js experimenting with Go route handlers, and a set of articles on MCP, data contracts, mutation testing and Postgres race conditions.

## Key takeaways

- Datadog's biggest metrics queries scan terabytes across millions of time series; high-cardinality tags make group-bys expensive and naive distribution adds network and coordination costs.
- Their approach: take the DataFusion physical plan, insert network boundaries where data must be repartitioned, schedule stages across workers, and stream Arrow record batches instead of materialising each stage.
- Partitioning by both time and series ID lets a hot time range be split across workers; aggregations are the points where pipelines must wait for input.
- A representative query went from about 420 ms on 4 cores to 42 ms on 16 cores (about 2.5x better per core) in a local benchmark; gains come from designing partitioning, aggregation and data movement together.
- Postgres traps called out: connection churn, JSONB rewrites, and long-running transactions.
- Shopify peaked at 13.1 million edge requests per second over BFCM across two CDNs; Uber's AutoClean combined agents, deterministic transforms, CI and human review to remove about 16,000 stale flags.
- Python tip: `zip(..., strict=True)` (3.10+) raises on length mismatch instead of silently truncating.

## Worth learning next

- Postgres connection pooling (PgBouncer / RDS Proxy) for Node.js services to avoid connection churn.
- Handling race conditions with row locks, `SELECT ... FOR UPDATE` and unique constraints instead of app-level checks.
- MCP's wire protocol (JSON-RPC over HTTP) for building tool servers.
