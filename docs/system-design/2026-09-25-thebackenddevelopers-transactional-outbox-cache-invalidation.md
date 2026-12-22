---
title: "Beyond Busting Caches: Transactional Outbox Patterns for Invalidation"
source: "The Backend Developers"
date: 2026-09-25
topic: system-design
tags: [cache-invalidation, transactional-outbox, cdc, idempotency, dual-write]
link: "https://thebackenddevelopers.substack.com/p/beyond-busting-caches-transactional-14e"
gmail_thread: "1a0d76d0edcccb6c"
---

## Summary

A practical case for driving cache invalidation from the transactional outbox instead of deleting cache keys in the request path. Every write commits the domain row and an outbox event in one transaction; a relay (polling worker or CDC such as Debezium) publishes the event to a broker; consumers invalidate caches idempotently. It includes a SQLAlchemy outbox example, compares relays and brokers, and ends with pushing invalidations to the browser via SSE and a stale-while-revalidate fetch wrapper.

## Key takeaways

- Database and cache cannot be updated atomically, so every "write then bust" ordering eventually races; delete-after-commit can be undone by an in-flight read that repopulates the old value.
- TTL-only invalidation causes thundering herds when a hot key expires under load.
- Make the database transaction the single point of atomicity: domain row and outbox row commit together or not at all, and caches are derived from committed events.
- Relay choice is about footprint: a poller (for example every 100 ms) is simple and fine for cache refresh lag; CDC/logical decoding streams outbox rows without competing for app connections.
- Delivery is at-least-once, so handlers must be idempotent: plain `DEL key` (a repeat is a no-op) or versioned keys like `orders:123:v42`; never "increment" or "toggle" on an event.
- Close the loop to clients with SSE notifications and a version header so browsers revalidate in the background instead of polling.
- Broker options: Debezium + Kafka/Confluent for large fleets, NATS JetStream when Kafka is too heavy.

## Links

- [Beyond Busting Caches: Transactional Outbox Patterns for Invalidation](https://thebackenddevelopers.substack.com/p/beyond-busting-caches-transactional-14e) — The post itself; no reference links in the email.

## Packages and tools

- [SQLAlchemy](https://www.sqlalchemy.org/) — Python ORM used for the outbox example. · area: databases-orms
- [Debezium](https://debezium.io/) — CDC connectors that stream committed outbox rows to Kafka. · area: messaging-queues
- [NATS JetStream](https://docs.nats.io/nats-concepts/jetstream) — Lighter persistent broker suggested for invalidation events. · area: messaging-queues
- [Argo Events](https://argoproj.github.io/argo-events/) — Kubernetes-native event workflows that can act as a relay. · area: devops-infra

## Worth learning next

- Implementing an outbox table and poller in a Node.js/Postgres service, using `SELECT ... FOR UPDATE SKIP LOCKED` for safe concurrent relays.
- Server-Sent Events from Node.js for pushing cache invalidations to browsers.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/beyond-busting-caches-transactional-14e
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d76d0edcccb6c)
