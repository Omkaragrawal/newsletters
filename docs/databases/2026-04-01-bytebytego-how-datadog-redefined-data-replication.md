---
title: "How Datadog Redefined Data Replication"
source: "ByteByteGo"
date: 2026-04-01
topic: databases
tags: [cdc, debezium, kafka, postgres, schema-evolution, replication]
link: "https://blog.bytebytego.com/p/how-datadog-redefined-data-replication"
gmail_thread: "19d49aef05d6f66d"
---

## Summary

Datadog's Metrics Summary page joined 82,000 active metrics with 817,000 metric configurations for one customer on every load and filter click, with p90 latency at 7 seconds. Index and query tuning did not hold, because the shared Postgres was being asked to act as a search engine. Datadog moved search off Postgres with change data capture: Debezium reads the write-ahead log, streams changes into Kafka, and sink connectors write denormalised documents into a search platform, while the application keeps writing to Postgres unchanged. The post covers why they chose asynchronous replication, how they kept schema changes from breaking consumers, and how Temporal workflows turned one pipeline into a self-service replication platform.

## Key takeaways

- When a query is slow because the workload is wrong for the database (full-text-style filtering over large denormalised joins on an OLTP store), stop tuning and replicate the data into an engine built for that workload.
- CDC from the Postgres WAL (`wal_level=logical`, replication slots, publications) lets other systems follow every insert, update and delete without changing application writes.
- Async replication keeps the writer independent of slow or unhealthy consumers; the cost is replication lag (a few hundred milliseconds here), which is fine for search and dashboards but not for read-your-own-write flows.
- Kafka between Debezium and sinks gives durability and replay: a consumer that goes down resumes from its offset without losing changes.
- Two-layer schema safety: a validator that inspects migration SQL and blocks risky changes (for example adding `NOT NULL`) without coordination, plus a Schema Registry in backward-compatible mode with Avro, so only additive-optional changes or removals pass.
- A single pipeline needs seven or more manual steps (users, slots, publications, Debezium, topics, heartbeat tables, sinks); orchestrating them as retryable Temporal workflows is what made it a platform, later reused for Postgres-to-Postgres, Postgres-to-Iceberg, Cassandra and cross-region Kafka replication.
- With only a few simple flows this is overkill: a batch sync or a read replica may be enough.

## Links

- [Replication redefined: How we built a low-latency, multi-tenant data replication platform](https://www.datadoghq.com/blog/engineering/cdc-replication-search/) — Datadog's own engineering post the article is based on: the Metrics Summary bottleneck, the Debezium and Kafka CDC design, schema evolution controls and the Temporal-based automation; summary from the issue. (not read: fetch limit)

## Packages and tools

- [Debezium](https://github.com/debezium/debezium) — Open-source CDC platform that reads database logs (Postgres WAL here) and emits change events to Kafka · area: messaging-queues
- [Apache Kafka](https://kafka.apache.org) — Durable log between the CDC source and every sink, with replay · area: messaging-queues
- [Confluent Schema Registry](https://github.com/confluentinc/schema-registry) — Stores Avro schemas and enforces backward compatibility on new versions · area: messaging-queues
- [Apache Avro](https://avro.apache.org) — Binary serialization format with schema evolution rules · area: data-validation
- [Temporal](https://github.com/temporalio/temporal) — Durable workflow engine used to provision pipelines step by step with retries and rollback · area: devops-infra
- [Elasticsearch](https://github.com/elastic/elasticsearch) — Search engine that serves the denormalised documents · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Source OLTP database; its WAL feeds the pipeline · area: databases-orms
- [Apache Iceberg](https://iceberg.apache.org) — Table format targeted by Datadog's later Postgres-to-Iceberg pipelines · area: databases-orms

## Worth learning next

- Set up Debezium's Postgres connector into Kafka locally (Docker Compose) and consume the change events from a Node.js service with KafkaJS.
- Schema Registry compatibility modes (backward, forward, full) and which migrations each one allows.
- The outbox pattern versus raw table CDC for publishing domain events.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-datadog-redefined-data-replication
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d49aef05d6f66d)
