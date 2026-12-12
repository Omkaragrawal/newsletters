---
title: "8 Event-Driven Patterns You Should Be Able to Explain in an Interview"
source: "System Design Nuggets"
date: 2026-11-23
topic: kafka-messaging
tags: [event-driven, interview-prep, idempotency, schema-evolution]
link: "https://designgurus.substack.com/p/8-event-driven-architecture-patterns"
gmail_thread: "1a2074f0325da2e1"
---

## Summary

An interview-oriented guide to event-driven architecture that starts from the point that event-driven failures are quiet: lost, duplicated or reordered messages and lagging consumers do not crash anything. The email version covers the foundations and the first two patterns (event notification and event-carried state transfer) before the rest is cut off for paid readers.

## Key takeaways

- An event is an immutable past-tense fact (`OrderPlaced`); a command (`PlaceOrder`) asks for something and can be rejected.
- Delivery is at-least-once in practice, so consumers must be idempotent; ordering only holds within a partition or key.
- Treat event schemas as a contract: evolve them additively and use a schema registry.
- Event notification: publish a thin event with an ID and let consumers call back. Maximum decoupling, but the callback re-creates runtime coupling, data can be stale by the time it is read, and the end-to-end flow is hard to see.
- Event-carried state transfer: put the needed state (plus a version) in the event so consumers keep a local replica and keep working when the producer is down.

## Links

- [8 Event-Driven Patterns You Should Be Able to Explain in an Interview](https://designgurus.substack.com/p/8-event-driven-architecture-patterns) — The post itself. The free part covers events versus commands, delivery and ordering, schema contracts, event notification and the start of event-carried state transfer; patterns 3 to 8 are for paid subscribers, and the post cites no outside sources.

## Worth learning next

- Idempotent Kafka consumers in Node.js (dedupe keys, upserts, outbox/inbox tables).
- Schema registry with Avro or Protobuf and compatibility modes.

## Source

- Issue on the web: https://designgurus.substack.com/p/8-event-driven-architecture-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2074f0325da2e1)
