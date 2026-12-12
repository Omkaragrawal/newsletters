---
title: "Transactional Outbox Pattern"
source: "System Design Primer"
date: 2026-10-16
topic: kafka-messaging
tags: [transactional-outbox, event-driven, at-least-once, idempotency, cdc]
link: "https://systemdesignprimer.substack.com/p/transactional-outbox-pattern"
gmail_thread: "1a143d83f024d2ee"
---

## Summary

The lesson starts from the dual-write problem: a service that commits an order and then publishes an `OrderPlaced` event can crash between the two writes, leaving a charged customer and no event, with nothing in the logs. Reordering the writes only swaps one failure for another, try/catch cannot help a crashed process, and two-phase commit is rarely supported by brokers and couples their availability to the database. The outbox pattern fixes this by writing the event as a row in an outbox table inside the same database transaction as the business change, then having a separate relay publish those rows to the broker. The trade is a short delivery delay in exchange for never losing an event, with at-least-once rather than exactly-once delivery.

## Key takeaways

- One business action writing to both a database and a broker cannot be made atomic by ordering the writes; either order loses or invents events on a crash.
- Insert the business row and the outbox row in one transaction so both commit or neither does.
- A relay publishes outbox rows and marks them sent; it can poll every 100 ms to a second, or follow the write-ahead log with change data capture.
- If the relay crashes after publishing but before marking a row, the event is sent again, so consumers must be idempotent.
- The database becomes the single source of truth and the broker catches up, which removes the need for distributed transactions.

## Links

- [Transactional Outbox Pattern](https://systemdesignprimer.substack.com/p/transactional-outbox-pattern) — The post itself, which cites no outside sources or products. The free part walks through the dual-write problem, storing the event as a row in the same transaction, and the relay that can publish a row twice; the change data capture variant is left for a later part.

## Worth learning next

- Build an outbox in a Node.js service with Postgres and a polling relay to Kafka, then replace the poller with Debezium CDC.
- Add consumer-side deduplication (a processed-event table keyed by event id) to handle redelivery safely.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/transactional-outbox-pattern
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a143d83f024d2ee)
