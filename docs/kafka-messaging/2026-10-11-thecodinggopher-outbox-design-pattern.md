---
title: "The Outbox Design Pattern"
source: "The Coding Gopher"
date: 2026-10-11
topic: kafka-messaging
tags: [outbox-pattern, dual-writes, cdc, debezium, event-driven]
link: "https://thecodinggopher.substack.com/p/the-transactional-outbox-pattern"
gmail_thread: "1a1279e6fdd2d6d0"
---

## Summary

An explainer on the transactional outbox pattern as the fix for the dual-write bug: saving a row and then publishing an event can lose events or emit phantom ones because no transaction spans the database and the broker. It shows the outbox table, the two ways to relay events (polling with `SKIP LOCKED`, or log tailing/CDC with Debezium), and when to choose each. The email stops before the "two things you have to design for" section.

## Key takeaways

- Dual write fails both ways: DB commit succeeds but publish fails (paid order, no shipment), or publish succeeds but the DB rolls back (shipment for a non-existent order). Retrying the publish can't help if the process dies between the two lines.
- Write the event as a row in an `outbox` table in the same transaction as the business data; a separate relay publishes it, so a crash right after commit loses nothing.
- Include `aggregate_id` in the outbox row so events can later be partitioned by entity and stay ordered per aggregate.
- Polling relay: `SELECT ... WHERE published_at IS NULL ORDER BY id LIMIT 100 FOR UPDATE SKIP LOCKED`; `SKIP LOCKED` lets several workers run without grabbing the same rows; 500 ms polling gives ~250 ms median delivery.
- CDC relay: tail the Postgres WAL or MySQL binlog with Debezium (which has an outbox router), giving millisecond latency and log ordering, at the cost of Kafka Connect and replication-slot management. Poll until it hurts, then move to CDC.
- Schedule outbox cleanup from day one, or it becomes your biggest table and slows the transactions writing to it.

## Links

- [The Outbox Design Pattern](https://thecodinggopher.substack.com/p/the-transactional-outbox-pattern) — The post itself; its other links are a sponsor slot.

## Packages and tools

- [Debezium](https://debezium.io/) — CDC platform that tails database logs and ships an outbox event router. · area: messaging-queues
- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Runtime typically hosting Debezium connectors. · area: messaging-queues

## Worth learning next

- Implementing an outbox relay in Node.js with Postgres `FOR UPDATE SKIP LOCKED` and KafkaJS, plus idempotent consumers.
- Postgres logical replication slots and what happens when a CDC consumer falls behind.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/the-transactional-outbox-pattern
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1279e6fdd2d6d0)
