---
title: "How Figma Upgraded Data Pipeline from Multi-Day Latency to Real-Time"
source: "ByteByteGo"
date: 2026-05-12
topic: kafka-messaging
tags: [cdc, kafka, data-pipelines, snowflake, data-engineering, case-study]
link: "https://blog.bytebytego.com/p/how-figma-upgraded-data-pipeline"
gmail_thread: "19e1cd39b0cc197f"
---

## Summary

A case study of how Figma replaced a daily full-table copy from RDS PostgreSQL into Snowflake with incremental synchronisation built on change data capture. By 2023 the full sync took about six hours a day (days for the biggest tables) and needed dedicated export replicas that cost millions a year. The new pipeline combines RDS snapshot exports to S3, a CDC stream into Kafka (one topic per table) and Snowflake merge procedures on a schedule, plus an independent validation workflow and two-tier automation. Freshness went from 30+ hours to under three, with no major incidents.

## Key takeaways

- Bootstrapping CDC needs a snapshot plus the change stream, and the stream's start offset must be earlier than the snapshot time: overlapping events become duplicates that the merge can absorb, while a gap silently loses data.
- Kafka between the OLTP database and the warehouse decouples them: if Snowflake is down or slow, change events wait in the topic and nothing is lost.
- Merge frequency is a cost dial, not a fixed limit: the default is every three hours, and teams that need it (billing) pay for 30-minute merges.
- Validate with an independent path: Figma weekly re-bootstraps each table into a temporary schema, aligns it to the same CDC point in time and compares cell by cell, so a bug in the main path can't hide in a check that reuses it.
- Version every bootstrap artifact except the user-facing view, and promote new versions with an atomic view swap for zero-downtime re-bootstraps and schema changes.
- Buy-versus-build: vendor CDC tools were 5-10x the cost at Figma's scale, couldn't use RDS's snapshot-to-S3 export, and struggled with the volume.
- Full-table syncs (SELECT * each run) scale with table size, not change volume; incremental sync scales with what actually changed.

## Links

- [From multi-day latency to near real-time insights: Figma's data pipeline upgrade](https://www.figma.com/blog/figmas-data-pipeline-upgrade/) — Figma's own write-up: RDS snapshot exports to S3, Kafka Connect CDC on Amazon MSK with a Snowflake connector, custom Snowflake merge procedures and tasks, and AWS Step Functions automation with bootstrap and validation workflows; data now three hours old or less (configurable to minutes), tables ten times larger handled, multimillion-dollar yearly savings.
- [Change data capture](https://en.wikipedia.org/wiki/Change_data_capture) — Overview of CDC as a family of patterns for tracking deltas so downstream systems process only changes: timestamp columns, version numbers and status flags, triggers writing to queue tables, and reading the transaction log.

## Packages and tools

- [Apache Kafka](https://github.com/apache/kafka) — Buffers per-table CDC events between the production database and the warehouse. · area: messaging-queues
- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Connector framework Figma used for CDC and the Snowflake sink. · area: messaging-queues
- [Amazon MSK](https://aws.amazon.com/msk/) — Managed Kafka service hosting the CDC topics. · area: messaging-queues
- [Amazon RDS for PostgreSQL](https://aws.amazon.com/rds/postgresql/) — Source OLTP database; its snapshot export to S3 removes the need for export replicas. · area: databases-orms
- [Snowflake](https://www.snowflake.com/) — Analytics warehouse; stored procedures merge the change stream into tables. · area: databases-orms
- [AWS Step Functions](https://aws.amazon.com/step-functions/) — Orchestrates bootstrap, validation and onboarding workflows. · area: devops-infra
- [Amazon S3](https://aws.amazon.com/s3/) — Landing zone for table snapshots. · area: devops-infra

## Worth learning next

- Debezium with PostgreSQL logical replication into Kafka, and how to pick the snapshot/stream overlap point.
- Idempotent merge (upsert by key plus ordering column) so duplicate CDC events are harmless.
- Designing reconciliation checks that run on an independent path from the pipeline they verify.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-figma-upgraded-data-pipeline
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1cd39b0cc197f)
