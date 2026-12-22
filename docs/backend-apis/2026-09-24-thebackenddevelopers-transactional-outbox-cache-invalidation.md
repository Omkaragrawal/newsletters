---
title: "Beyond Busting Caches: Transactional Outbox Patterns for Invalidation"
source: "The Backend Developers"
date: 2026-09-24
topic: backend-apis
tags: [caching, outbox-pattern, cdc, idempotency, consistency]
link: "https://thebackenddevelopers.substack.com/p/beyond-busting-caches-transactional"
gmail_thread: "1a0d1fb2c430d673"
---

## Summary

Explains why updating a database and a cache separately (dual writes) always ends in stale data, and how the transactional outbox pattern fixes cache invalidation: write the domain row and an outbox event in one transaction, relay the events by polling or CDC to a broker, and make invalidation handlers idempotent. It ends by pushing invalidations to the browser with SSE or a stale-while-revalidate fetch wrapper. Includes SQLAlchemy and JavaScript examples.

## Key takeaways

- Write the domain change and an outbox row in the same database transaction; the outbox row exists only if the change committed, so the database becomes the single point of atomicity.
- Deleting the cache key right after a write still races: an in-flight read can repopulate the old value after the delete.
- TTL-only invalidation causes thundering herds when a hot key expires under load.
- Relay options: a polling worker (simple, adds poll-interval latency, competes for DB connections) or CDC from the write-ahead log with Debezium into Kafka or NATS JetStream (no app code in the hot path).
- Delivery is at-least-once, so handlers must be idempotent: versioned keys, or plain "delete key" (a no-op when repeated); never increment or toggle on an event.
- Close the loop to the frontend with SSE notifications or a version header that tells the client to revalidate.

## Links

- [Beyond Busting Caches: Transactional Outbox Patterns](https://thebackenddevelopers.substack.com/p/beyond-busting-caches-transactional) — The full post with code (not read: from issue text).

## Packages and tools

- [Debezium](https://debezium.io) — CDC platform that streams committed DB changes (including outbox rows) to Kafka · area: messaging-queues
- [NATS JetStream](https://docs.nats.io/nats-concepts/jetstream) — Lighter persistent broker alternative to Kafka for invalidation events · area: messaging-queues
- [Confluent Cloud](https://www.confluent.io/confluent-cloud/) — Managed Kafka with schema registry and connectors · area: messaging-queues
- [Argo Events](https://argoproj.github.io/argo-events/) — Kubernetes-native event-driven workflow tool usable as a relay · area: devops-infra
- [SQLAlchemy](https://www.sqlalchemy.org) — Python ORM used for the outbox example · area: databases-orms

## Worth learning next

- Implement an outbox table plus a polling relay in a Node.js service, then compare with Debezium on Postgres logical replication.
- Read up on Postgres logical decoding and replication slots.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/beyond-busting-caches-transactional
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d1fb2c430d673)
