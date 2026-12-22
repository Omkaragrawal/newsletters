---
title: "Change Data Capture: The Hidden Engine of Real-Time Backends"
source: "The Backend Developers"
date: 2026-09-25
topic: databases
tags: [cdc, postgres, kafka, idempotency, data-pipelines]
link: "https://thebackenddevelopers.substack.com/p/change-data-capture-the-hidden-engine"
gmail_thread: "1a0d7683d235242b"
---

## Summary

A deep dive on log-based Change Data Capture as the replacement for nightly batch ETL. It compares polling, triggers and transaction-log reading, then walks through PostgreSQL logical decoding (wal_level, replication slots, `START_REPLICATION`, the wal2json plugin) with a small psycopg2 consumer. The second half covers what makes CDC hard in production (schema changes, at-least-once delivery, the initial snapshot) and the 2026 tool landscape from Debezium plus Kafka to Kafka-less and managed options.

## Key takeaways

- A logical replication slot stops Postgres from recycling WAL you have not consumed; an abandoned or stuck slot fills the disk and can take production down, so monitor slot lag and ack progress (standby status updates).
- Use the streaming replication protocol rather than polling `pg_logical_slot_get_changes()` for real-time pipelines.
- wal2json update events carry `oldkeys` (the pre-update primary key) separately from new values; ignore it and you lose before-state needed for deletes and history tables.
- CDC is usually at-least-once, so sinks must be idempotent: upsert by primary key so replaying an event any number of times gives the same end state.
- Initial load: record the LSN low-watermark, snapshot, then reconcile changes that landed during the snapshot, or you lose or duplicate rows written mid-copy.
- Plan DDL with a versioned schema registry; a new column can break every consumer.
- Choose by need: DIY for learning or one tight use case, Debezium + Kafka for fan-out to many services, Kafka-less tools (RisingWave, BladePipe) for DB-to-warehouse, managed SaaS (Fivetran, Striim) to skip the ops.

## Links

- [Change Data Capture: The Hidden Engine of Real-Time Backends](https://thebackenddevelopers.substack.com/p/change-data-capture-the-hidden-engine) — The post itself; its eight references (CDC tool comparisons from Kestra, RisingWave, BladePipe and others) were tracking redirects that could not be resolved.

## Packages and tools

- [Debezium](https://debezium.io/) — Open-source log-based CDC connectors that publish database changes to Kafka. · area: messaging-queues
- [wal2json](https://github.com/eulerto/wal2json) — PostgreSQL logical decoding output plugin that emits changes as JSON. · area: databases-orms
- [psycopg2](https://www.psycopg.org/) — Python PostgreSQL driver with replication-protocol support, used in the example. · area: databases-orms
- [RisingWave](https://risingwave.com/) — Streaming database offered as a Kafka-less CDC option. · area: databases-orms

## Worth learning next

- Running Debezium against Postgres and consuming change events with KafkaJS, including idempotent upserts.
- Schema evolution with a schema registry (Avro or Protobuf) for event streams.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/change-data-capture-the-hidden-engine
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d7683d235242b)
