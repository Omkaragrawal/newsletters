---
title: "How Tickets system Sync DATA?"
source: "Better Engineering from Better Engineers"
date: 2026-09-25
topic: databases
tags: [cdc, kafka, dual-write, data-pipelines]
link: "https://betterengineers.substack.com/p/how-tickets-system-sync-data"
gmail_thread: "1a0d60c30998efe3"
---

## Summary

A short primer on Change Data Capture (CDC) as the way to keep search indexes, caches, warehouses and other services in sync with a primary database. It explains why CDC avoids the dual-write problem and compares the three ways to capture changes: reading the database's transaction log, polling by timestamp, and triggers writing to audit tables. The email opens with a list of the author's earlier case-study posts.

## Key takeaways

- Writing to the database and then publishing an event or updating a cache from application code breaks when one step succeeds and the other fails; CDC keeps the database as the single source of truth and derives everything else from it.
- Log-based CDC (Postgres WAL, MySQL binlog, Oracle redo logs) is the standard: no query load, no app changes, captures deletes, but needs admin access to the log.
- Timestamp polling (`updated_at > last_polled`) is simple but loads the database, adds polling-interval latency and misses hard deletes unless you soft-delete.
- Trigger-based CDC works on almost any RDBMS and allows custom transforms, but every write now costs extra internal writes, raising write latency.

## Links

- [How Tickets system Sync DATA?](https://betterengineers.substack.com/p/how-tickets-system-sync-data) — The post itself; the case-study list at the top (stock trading app, Google News, Uber Eats, WhatsApp, autocomplete, Stripe, task scheduler, TinyURL, Instagram, notifications, food delivery) links to the author's older posts through redirects that could not be resolved.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Streaming platform that log-based CDC connectors publish row changes to. · area: messaging-queues

## Worth learning next

- Debezium with Postgres logical replication into Kafka, and consuming those events from a Node.js service.
- Transactional outbox as the alternative when you cannot read the database log.

## Source

- Issue on the web: https://betterengineers.substack.com/p/how-tickets-system-sync-data
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d60c30998efe3)
