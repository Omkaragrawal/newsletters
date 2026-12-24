---
title: "How Agoda Built a Single Source of Truth for Financial Data"
source: "ByteByteGo"
date: 2026-03-03
topic: databases
tags: [data-pipelines, data-quality, data-contracts, reconciliation, case-study]
link: "https://blog.bytebytego.com/p/how-agoda-built-a-single-source-of"
gmail_thread: "19cb48d071654fb2"
---

## Summary

Agoda's data engineering, BI and analytics teams each ran their own pipelines over the same financial data (sales, costs, revenue, margins), which led to duplicate reads of the same sources, different definitions of the same metric and no shared monitoring. Agoda replaced them with FINUDP (Financial Unified Data Pipeline), a single Apache Spark pipeline that processes millions of bookings a day into a data lake for finance, planning and ledger teams. The article walks through its freshness, reliability and maintainability requirements, the quality practices behind it (shadow testing, staging, data contracts, multi-level alerting, ML anomaly detection), the migration pains and the trade-offs of centralising.

## Key takeaways

- Shadow testing for data code: every pipeline change runs old and new versions on the same production data in a test environment, and a diff of the outputs is posted into the code review, so reviewers see the data impact before merge.
- Data contracts come in two kinds: detection contracts watch real production data and alert the source team on violations; preventative contracts run in the producer's CI so bad data never gets published.
- Alerting is layered: email on any job failure, Slack notifications from a job-monitoring service, then a freshness checker (GoFresh) that pages the 24/7 Network Operations Center when target columns aren't updated on time against an hourly SLA.
- Column-level validation runs as soon as data lands and stops the pipeline on any rule violation, so bad data doesn't cascade; a separate tool (Quilliup) compares target tables with sources and alerts past a variance threshold.
- Consolidation first made the run take about five hours; query tuning, partitioning, orchestration and infrastructure changes brought it to about 30 minutes.
- The hardest problem was semantic, not technical: legacy pipelines disagreed on definitions, so the team documented each metric's meaning, ran gap analyses and held stakeholder workshops to agree on one definition.
- Centralising costs velocity: datasets now wait on shared upstream dependencies, any change needs a whole-pipeline quality check, and governance needs every stakeholder's sign-off. Agoda accepted that for consistency; uptime reached 95.6% against a 99.5% goal.

## Links

- [Agoda unified data pipeline (InfoQ)](https://www.infoq.com/news/2026/01/agoda-unified-data-pipeline) — News write-up of Agoda consolidating its financial pipelines into one Spark pipeline, one of the article's two references; summary from the issue. (not read: fetch limit)

## Packages and tools

- [Apache Spark](https://spark.apache.org/) — Distributed processing engine that runs FINUDP's execution layer · area: databases-orms

## Worth learning next

- Add shadow testing to a backend data job: run the old and new code on the same input and diff the outputs in CI.
- Write a preventative data contract for an event your service publishes to Kafka (schema plus value rules checked in the producer's CI).
- Compare freshness SLAs and partition-count checks with what you monitor on your own webhook ingestion tables.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-agoda-built-a-single-source-of
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb48d071654fb2)
