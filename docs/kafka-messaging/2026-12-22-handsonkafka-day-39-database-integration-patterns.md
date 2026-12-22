---
title: "Day 39: Database Integration Patterns"
source: "Hands On Kafka"
date: 2026-12-22
topic: kafka-messaging
tags: [kafka-connect, cdc, postgres, conflict-resolution, kafka]
link: "https://handsonkafka.substack.com/p/day-39-database-integration-patterns-d9a"
gmail_thread: "1a29c043344274c9"
---

## Summary

Day 39 of the StreamSocial Kafka course (Java and Spring Boot edition) builds a custom JDBC source connector for Kafka Connect with two sync modes, bulk and incrementing, and tests both against real Postgres. It states openly that incrementing mode misses updates to rows it has already read, and places conflict resolution in the database upsert rather than in the connector. Homework adds a timestamp+incrementing mode to close that gap.

## Key takeaways

- Incrementing mode (WHERE id > lastSeenId) never sees updates to rows it already read, because an UPDATE doesn't change the id; real JDBC connectors combine timestamp and id to catch changes.
- Combine two ordering columns with a tuple comparison, WHERE (updated_at, id) > (?, ?) ORDER BY updated_at, id, so rows with the same timestamp are neither missed nor reprocessed.
- Bulk mode re-reads the whole table every poll: it never misses a row but republishes every unchanged row each time.
- Track the source position in Connect's offset storage (OffsetStorageReader) so the task resumes after a restart instead of reprocessing.
- Conflict resolution belongs where data is written, not in the connector: an upsert with ON CONFLICT ... DO UPDATE SET score = GREATEST(existing, new) means a lower-value interaction can never lower a score.
- Build the connector yourself when a third-party plugin's isolated classloader can't see the database driver you already bundle.

## Links

- [streamsocial-java-p: day39 source](https://github.com/sysdr/streamsocial-java-p/tree/main/day39-v2-streamsocial-source/streamsocial) — Code for the lesson: the upserter, the JDBC source task with both modes, Testcontainers tests and the verification script. (not read: from issue text)

## Packages and tools

- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Framework for source and sink connectors; the lesson writes a custom JDBC source task. · area: messaging-queues
- [kafka-connect-jdbc](https://github.com/confluentinc/kafka-connect-jdbc) — Confluent's JDBC connector, whose bulk, incrementing and timestamp+incrementing modes the lesson mirrors. · area: messaging-queues
- [Debezium](https://debezium.io/) — Log-based CDC connector used in the previous lesson. · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org/) — Source database; GREATEST() in the upsert is the conflict rule. · area: databases-orms
- [Testcontainers](https://testcontainers.com/) — Runs a throwaway Postgres for the tests. · area: testing

## Worth learning next

- Polling (JDBC) vs log-based CDC (Debezium) for streaming Postgres changes into Kafka: what each misses (deletes, intermediate updates) and the load each puts on the database.
- Kafka Connect error handling (errors.tolerance, DLQ topics, retries), the next lesson's topic.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-39-database-integration-patterns-d9a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29c043344274c9)
