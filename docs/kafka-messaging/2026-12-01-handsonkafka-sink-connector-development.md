---
title: "Day 33: Sink Connector Development"
source: "Hands On Kafka"
date: 2026-12-01
topic: kafka-messaging
tags: [kafka-connect, sink-connector, idempotency, postgres, testcontainers]
link: "https://handsonkafka.substack.com/p/day-33-sink-connector-development-9e1"
gmail_thread: "1a22fdee1ce3e4c2"
---

## Summary

Builds a Kafka Connect sink connector that writes trending-hashtag counts into PostgreSQL, mirroring an earlier source connector. The lesson's main point is that "exactly-once export" to an external database does not come from Kafka transactions; Connect delivers to sink tasks at least once, so correctness comes from making each write idempotent with an upsert, proven by integration tests against a real Postgres container.

## Key takeaways

- Sink connectors scale horizontally: `taskConfigs(maxTasks)` returns identical configs and Connect's consumer group spreads partitions across tasks, unlike a single-file source that is capped at one task.
- Kafka transactions only cover writes inside Kafka; restarts, rebalances and retries can redeliver records to `put()`, so the external write must tolerate duplicates.
- `INSERT ... ON CONFLICT (key) DO UPDATE SET ... = EXCLUDED...` makes redelivery harmless while still applying real updates for the same key.
- Test both directions: duplicate records leave one unchanged row, and a genuinely new value for the same key updates it; a "dedup" that drops updates is a bug.
- Claims about database behaviour need a real database in tests (Testcontainers), whereas pure in-process logic can be unit tested; wrap each batch in a single transaction and roll back on failure.

## Links

- [StreamSocial Day 33 source code](https://github.com/sysdr/streamsocial-java-p/tree/main/day33-v2-streamsocial-source/streamsocial) — The course repository folder with the sink connector, the Postgres upsert logic and the integration tests for this lesson. (not read: failed)
- [Day 33 demo video](https://www.youtube.com/watch?v=DW44uJGYsu8) — A short video that builds a Kafka Connect sink connector writing to PostgreSQL with idempotent UPSERTs, covering at-least-once redelivery, batch transactions, scaling out and integration tests with Docker and Testcontainers.

## Packages and tools

- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Kafka's framework for source and sink connectors; it delivers records to sink tasks at least once, so writes must be idempotent · area: messaging-queues
- [Apache Kafka](https://kafka.apache.org) — The broker holding the trending-hashtag topic that the sink connector reads · area: messaging-queues
- [Spring Boot](https://spring.io/projects/spring-boot) — Framework used for the StreamSocial application around the connector · area: web-frameworks
- [PostgreSQL](https://www.postgresql.org) — The target database; the connector writes with INSERT ... ON CONFLICT upserts · area: databases-orms
- [Testcontainers](https://testcontainers.com) — Starts a real Postgres container (PostgreSQLContainer) for the connector's integration tests · area: testing
- [Docker](https://www.docker.com) — Runs Kafka, Connect and Postgres locally for the lesson · area: devops-infra
- [Maven](https://maven.apache.org) — Builds the connector and runs the tests · area: build-tooling
- [psql](https://www.postgresql.org/docs/current/app-psql.html) — Postgres command-line client used to check the written rows · area: cli-terminal
- [curl](https://curl.se) — Used to register and check the connector through the Connect REST API · area: cli-terminal

## Worth learning next

- Kafka Connect single message transforms (SMTs) and the JDBC sink connector's built-in upsert mode.
- Idempotent consumer patterns in Node.js (KafkaJS) writing to Postgres with upserts or a processed-message table.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-33-sink-connector-development-9e1
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22fdee1ce3e4c2)
