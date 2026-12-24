---
title: "System Design Interview: Design Airbnb"
source: "System Design One"
date: 2026-01-15
topic: system-design
tags: [system-design-interview, concurrency, idempotency, acid, capacity-estimation]
link: "https://newsletter.systemdesign.one/p/airbnb-system-design"
gmail_thread: "19bc16da9c2350f9"
---

## Summary

A guest post that designs a hotel reservation system like Airbnb or Booking.com in interview style. It covers clarifying questions, functional and non-functional requirements, back-of-the-envelope numbers from Booking Holdings' real volume, a service-oriented high-level design (Hotel, Rate, Reservation, Payment, Notification and Search services over PostgreSQL, Redis and Elasticsearch) and the REST API. The email and web page cut off at the data model, so the concurrency, scaling and failure sections are paywalled.

## Key takeaways

- The default failure is double booking: two requests both pass a SELECT availability check for the last room and both charge a card, so inventory needs strong consistency, not a read-then-write.
- The numbers show a read-heavy system: 1.1B room nights a year is about 550M bookings, ~1.5M a day, only ~17 write TPS, versus ~1,000 read QPS from ~17M daily visits; optimise reads and keep writes correct.
- Keep reservations and inventory in the same database so a local ACID transaction protects them; 2PC adds blocking and coordinator failure, and sagas add compensations and eventual consistency, neither worth it at ~17 TPS.
- Split services by scaling need, not by table: the Hotel/search side may need 10 instances while Reservation needs 3, but tightly coupled data stays together.
- The POST /v1/reservations call carries a client-generated reservationId as an idempotency key so repeated clicks don't create duplicate bookings.
- Inventory sizing: ~85,000 hotels x 10 room types x 730 days is ~620M rows (~62 GB raw, 500 GB+ with indexes and related tables), which already calls for an indexing and sharding plan.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org) — Primary transactional store holding reservations and inventory together · area: databases-orms
- [Redis](https://redis.io) — Cache for hot hotel and pricing data · area: databases-orms
- [Elasticsearch](https://www.elastic.co/elasticsearch) — Full-text, geo and filter search for hotel discovery · area: databases-orms

## Worth learning next

- Ways to stop double booking in PostgreSQL: SELECT ... FOR UPDATE, conditional UPDATE with a row count check, optimistic version columns, and exclusion constraints on date ranges.
- Idempotency keys end to end (client-generated ids, unique constraints, replaying stored responses) for a Node.js booking or payment API.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/airbnb-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc16da9c2350f9)
