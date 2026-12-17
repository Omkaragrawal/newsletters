---
title: "Week 21: Advanced Processing Integrations"
source: "System Design Course from Systemdr"
date: 2026-12-12
topic: devops-observability
tags: [logging, log-analytics, stream-processing, full-text-search, time-series]
link: "https://sdcourse.substack.com/p/week-21-advanced-processing-integrations"
gmail_thread: "1a269f0e31aa1601"
---

## Summary

The Week 21 capstone of the distributed log-processing course stitches Days 142-148 into one service, "InsightStream Analytics Hub", on port 8210. Each incoming log flows through full-text indexing, batch aggregates, anomaly scoring, windowed stream detection, time-series metrics, a BI export contract and a natural-language query step, all visible in one dashboard over HTTP and WebSocket. The email stops after the architecture overview.

## Key takeaways

- Batch and stream are complementary, not redundant: batch answers "what is true overall" (p95 by endpoint), stream answers "what is happening now" (a 5xx burst in the last 30 seconds).
- Dashboards should query a compact, stable time-series metrics table, not scan raw logs; treat that table as a contract.
- An inverted index is what makes "find payment errors" a lookup instead of a scan; the course uses SQLite FTS as a small stand-in for Elasticsearch.
- Production anomaly detection often starts as rolling baselines and thresholds; the hard part is choosing what to score, not the model.
- BI export is a product boundary: give BI tools a predictable schema and file contract (with token auth), never raw logs.
- Natural-language-to-query should aim at answering common questions safely (intent, then generated query, then result), not at understanding everything.

## Links

- [Week 21: Advanced Processing Integrations](https://sdcourse.substack.com/p/week-21-advanced-processing-integrations) — The lesson itself; the email covers the seven stages, core concepts and the pipeline architecture, and stops before the implementation. (not read: from issue text)

## Packages and tools

- [SQLite FTS5](https://www.sqlite.org/fts5.html) — SQLite's full-text search extension, used as the course's search index · area: databases-orms
- [Elasticsearch](https://www.elastic.co/elasticsearch) — The production search layer the course's index stands in for · area: databases-orms
- [Apache Spark](https://spark.apache.org) — Batch analytics engine the batch stage models · area: utilities
- [Apache Flink](https://flink.apache.org) — Stream processing engine the windowed detection stage models · area: messaging-queues

## Worth learning next

- Windowed complex event processing (tumbling vs sliding windows) in Kafka Streams or Flink for 5xx-storm and auth-spike alerts.
- Designing a metrics rollup table (per minute, per endpoint) that dashboards can read cheaply.

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-21-advanced-processing-integrations
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a269f0e31aa1601)
