---
title: "System Design : Change Data Capture Essentials"
source: "System Design From Scratch"
date: 2026-11-01
topic: kafka-messaging
tags: [cdc, kafka, wal, data-pipelines, search]
link: "https://systemdesignfromscratch.org/p/system-design-change-data-capture"
gmail_thread: "1a196ab23b144f4d"
---

## Summary

A short primer on Change Data Capture: how changes in a source-of-truth database get propagated to other stores used for search, analytics or debugging. It contrasts query-based polling with log-based CDC that reads the database's write-ahead log, and walks through a booking-site example where property data flows from a relational database through Debezium and Kafka into Elasticsearch.

## Key takeaways

- Query-based CDC (poll for rows changed in the last N seconds or with id > x) is simple but misses DELETEs entirely and collapses multiple updates within one polling window into the last one.
- Log-based CDC reads the WAL that the database already writes for durability and replication, so it captures every create, update and delete in order.
- Tools: Debezium for PostgreSQL (and others) publishing to Kafka; DynamoDB Streams as a native managed option on AWS.
- Typical search-indexing pipeline: DB WAL -> Debezium -> Kafka topic -> transform layer (e.g. a Lambda mapping relational rows to the search schema) -> batched writes to Elasticsearch -> search service reads from Elasticsearch.
- CDC decouples read-optimized stores from the transactional database instead of forcing complex filter queries onto it.

## Links

- [Debezium connector for PostgreSQL](https://debezium.io/documentation/reference/stable/connectors/postgresql.html) — Debezium's reference docs for its PostgreSQL source connector, which takes a consistent snapshot and then streams row-level inserts, updates and deletes from logical decoding into Kafka topics, usually one per table. It also covers snapshot modes, decoding plug-ins, configuration, monitoring and failure behaviour.
- [Change Data Capture video](https://www.youtube.com/watch?v=jlh8G8Txly4) — The author's video version of this CDC explainer for readers who prefer watching. (not read: failed)

## Packages and tools

- [Debezium](https://debezium.io/) — Open-source log-based CDC platform; its PostgreSQL connector reads the WAL and publishes change events to Kafka. · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org/) — Relational database used as the source of truth whose write-ahead log feeds the CDC pipeline. · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform carrying change events from Debezium to the consumers that update search. · area: messaging-queues
- [Amazon DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html) — Managed change stream for DynamoDB tables, named as the native CDC option on AWS. · area: databases-orms
- [AWS Lambda](https://aws.amazon.com/lambda/) — Serverless functions, used in the example as the transform step that maps relational rows to the search schema. · area: devops-infra
- [Elasticsearch](https://www.elastic.co/elasticsearch) — Search engine that receives batched writes and serves the booking site's property search. · area: databases-orms

## Worth learning next

- Run Debezium against Postgres into Kafka locally (Docker Compose) and consume the change events from a Node.js service.
- Ordering, schema evolution and replay concerns when CDC events feed multiple downstream consumers.

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/system-design-change-data-capture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a196ab23b144f4d)
