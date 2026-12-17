---
title: "Distributed Transactions: 2PC, Sagas, and the Outbox Pattern"
source: "System Design Interview Roadmap (systemdr)"
date: 2026-12-13
topic: system-design
tags: [distributed-transactions, saga-pattern, outbox-pattern, two-phase-commit, system-design-interview]
link: "https://systemdr.systemdrd.com/p/distributed-transactions-2pc-sagas"
gmail_thread: "1a26d74b4edfaefc"
---

## Summary

How to answer "charge the payment and decrement inventory atomically" when the two live in different services and databases. The post compares two-phase commit (strong but blocking), sagas (local transactions plus compensations, eventually consistent), and the transactional outbox that makes saga events reliable.

## Key takeaways

- The production answer is sagas plus the outbox: each step commits locally and writes its event to an outbox table in the same transaction; a relay publishes the outbox to Kafka at least once, so the event goes out if and only if the local commit happened.
- 2PC gives all-or-nothing across participants, but if the coordinator dies after "prepare" and before "commit", participants hold locks with no decision (the blocking problem). Name it, then move on.
- Sagas split the flow into local transactions (charge, reserve, confirm, notify) with compensating steps (refund if reservation fails). Choreography reacts to events with no central brain; orchestration has one saga coordinator call each step and handle failures.
- Sagas accept a visible in-between state (charged but not reserved). That's fine when compensations are reliable, but not where settlement must legally be all-or-nothing.
- Without an outbox, "commit then publish to Kafka" loses events when the publish fails after the commit, and the saga stalls. Because delivery is at least once, consumers must be idempotent.

## Links

- [Distributed Transactions: 2PC, Sagas, and the Outbox Pattern](https://systemdr.systemdrd.com/p/distributed-transactions-2pc-sagas) — The post itself, read from the email (free part of a paid lesson). Its other links are the subscribe page and a paid drill-card bundle, so none are listed.

## Worth learning next

- Implementing an outbox relay in Node.js with Postgres (polling vs logical replication / Debezium CDC into Kafka).
- Orchestrated sagas with a workflow engine (Temporal, AWS Step Functions) versus Kafka choreography.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/distributed-transactions-2pc-sagas
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26d74b4edfaefc)
