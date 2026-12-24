---
title: "Most System Design Mistakes Hide Between the Boxes"
source: "System Design Classroom"
date: 2026-05-30
topic: system-design
tags: [outbox-pattern, replication-lag, fan-out, backpressure, schema-evolution, idempotency]
link: "https://newsletter.systemdesignclassroom.com/p/most-system-design-mistakes-hide--between-the-boxes"
gmail_thread: "19e78d0c191f4901"
---

## Summary

Raul Junco starts from an order that returned 200 OK and was saved, but never sent an email, moved inventory or reached the warehouse, and argues that most design failures happen in the gaps between components rather than in the boxes on the diagram. He walks through five such gaps, each with what is at stake, a solution, a "do this tomorrow" step and the remaining caveats: the dual-write problem, read-write splitting and replication lag, fan-out from one action to many systems, queue depth as a slow failure, and schema evolution including changes in meaning. A sponsor slot promotes the open-sourced Cline SDK agent harness.

## Key takeaways

- Dual writes: saving an order and publishing `OrderCreated` are two operations that can half-succeed silently. Write the event into an outbox table in the same transaction and have a separate publisher drain it; delivery is still at-least-once, so consumers must be idempotent, and a growing outbox means the publisher is falling behind.
- Read replicas turn consistency into an application concern. Classify reads: "my order", payment status and balances go to the primary (or use read-your-writes routing for a short window after a user's write); recommendations, search and dashboards can read replicas or caches.
- Keep the synchronous critical path short (validate, authorise payment, reserve inventory, save) and move email, analytics, CRM and loyalty behind events, then add retries, dead-letter queues, correlation IDs and idempotency keys for the async part.
- Alert on oldest-message age, not just queue depth: 1,000 msg/s in against 800 msg/s out leaves 720,000 messages behind after an hour with nothing crashing. Don't just add consumers if the real bottleneck is the database or a rate limit downstream; apply backpressure and shed non-critical work.
- Change event and API schemas with expand/contract (emit old and new fields, migrate consumers, watch old-field usage, then remove). Changing what a field means (what "active" counts) is a breaking change even when the name and type stay the same, and needs a new contract.

## Worth learning next

- Implementing a transactional outbox in Node.js with Postgres and Kafka, or with Debezium change data capture instead of a polling publisher.
- Read-your-writes routing in a data-access layer over a primary and read replicas.
- Kafka consumer lag and oldest-message-age alerts, plus backpressure strategies for producers.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/most-system-design-mistakes-hide--between-the-boxes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e78d0c191f4901)
