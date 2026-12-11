---
title: "Day 33: Sink Connector Development"
source: "Hands On Kafka"
date: 2026-12-01
topic: kafka-messaging
tags: [kafka-connect, sink-connector, idempotency, postgres, testcontainers]
link: "https://handsonkafka.substack.com/p/day-33-sink-connector-development-9e1"
---

## Summary

Builds a Kafka Connect sink connector that writes trending-hashtag counts into PostgreSQL, mirroring an earlier source connector. The lesson's main point is that "exactly-once export" to an external database does not come from Kafka transactions; Connect delivers to sink tasks at least once, so correctness comes from making each write idempotent with an upsert, proven by integration tests against a real Postgres container.

## Key takeaways

- Sink connectors scale horizontally: `taskConfigs(maxTasks)` returns identical configs and Connect's consumer group spreads partitions across tasks, unlike a single-file source that is capped at one task.
- Kafka transactions only cover writes inside Kafka; restarts, rebalances and retries can redeliver records to `put()`, so the external write must tolerate duplicates.
- `INSERT ... ON CONFLICT (key) DO UPDATE SET ... = EXCLUDED...` makes redelivery harmless while still applying real updates for the same key.
- Test both directions: duplicate records leave one unchanged row, and a genuinely new value for the same key updates it; a "dedup" that drops updates is a bug.
- Claims about database behaviour need a real database in tests (Testcontainers), whereas pure in-process logic can be unit tested; wrap each batch in a single transaction and roll back on failure.

## Worth learning next

- Kafka Connect single message transforms (SMTs) and the JDBC sink connector's built-in upsert mode.
- Idempotent consumer patterns in Node.js (KafkaJS) writing to Postgres with upserts or a processed-message table.
