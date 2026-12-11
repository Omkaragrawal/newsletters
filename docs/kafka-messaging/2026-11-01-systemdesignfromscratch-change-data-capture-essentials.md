---
title: "System Design : Change Data Capture Essentials"
source: "System Design From Scratch"
date: 2026-11-01
topic: kafka-messaging
tags: [cdc, kafka, wal, data-pipelines, search]
link: "https://systemdesignfromscratch.org/p/system-design-change-data-capture"
---

## Summary

A short primer on Change Data Capture: how changes in a source-of-truth database get propagated to other stores used for search, analytics or debugging. It contrasts query-based polling with log-based CDC that reads the database's write-ahead log, and walks through a booking-site example where property data flows from a relational database through Debezium and Kafka into Elasticsearch.

## Key takeaways

- Query-based CDC (poll for rows changed in the last N seconds or with id > x) is simple but misses DELETEs entirely and collapses multiple updates within one polling window into the last one.
- Log-based CDC reads the WAL that the database already writes for durability and replication, so it captures every create, update and delete in order.
- Tools: Debezium for PostgreSQL (and others) publishing to Kafka; DynamoDB Streams as a native managed option on AWS.
- Typical search-indexing pipeline: DB WAL -> Debezium -> Kafka topic -> transform layer (e.g. a Lambda mapping relational rows to the search schema) -> batched writes to Elasticsearch -> search service reads from Elasticsearch.
- CDC decouples read-optimized stores from the transactional database instead of forcing complex filter queries onto it.

## Worth learning next

- Run Debezium against Postgres into Kafka locally (Docker Compose) and consume the change events from a Node.js service.
- Ordering, schema evolution and replay concerns when CDC events feed multiple downstream consumers.
