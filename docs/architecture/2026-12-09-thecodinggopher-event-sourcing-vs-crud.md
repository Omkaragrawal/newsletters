---
title: "When CRUD Isn't Enough: Moving to Event Sourcing"
source: "The Coding Gopher"
date: 2026-12-09
topic: architecture
tags: [event-sourcing, cqrs, crud, optimistic-concurrency]
link: "https://thecodinggopher.substack.com/p/event-sourcing-vs-crud"
---

## Summary

Compares CRUD (store the latest state, overwrite on change) with event sourcing (store immutable past-tense events and derive state by folding them). It walks through the write loop and concurrency control, what event sourcing buys you, what it costs, and when to choose each. The key framing: CRUD stores answers, event sourcing stores facts and derives answers.

## Key takeaways

- Event-sourced write loop: load the stream, rebuild state, check the business rule, append the new event with an expected version.
- Optimistic concurrency can be enforced in Postgres with a unique constraint on `(stream_id, version)`; the losing writer retries with fresh state.
- Events capture intent an UPDATE cannot (e.g. `AddressCorrected` vs `CustomerMoved` change the same field for different reasons).
- Benefits: free audit trail, time travel (state as of any moment), and new projections built by replaying history.
- Costs: replay time (fix with snapshots), event schema evolution (upcasting), GDPR deletion (crypto-shredding with per-user keys), and every query needs an eventually consistent projection.
- Event sourcing is a per-entity decision: use it where history is the business (ledgers, inventory, bookings); a CRUD table plus outbox/CDC is a common middle ground.

## Worth learning next

- Transactional outbox and CDC (Debezium) to publish change events from a Node.js service into Kafka.
- CQRS projection rebuilds and snapshotting strategies for high-volume streams.
