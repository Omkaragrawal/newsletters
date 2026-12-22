---
title: "Saga Pattern vs Two-Phase Commit (distributed transactions)"
source: "The Coding Gopher"
date: 2026-10-02
topic: architecture
tags: [distributed-transactions, saga-pattern, two-phase-commit, microservices, consistency]
link: "https://thecodinggopher.substack.com/p/saga-pattern-vs-two-phase-commit"
gmail_thread: "1a0fc28e52a97385"
---

## Summary

A comparison of the two standard answers to transactions that span several services and databases, using a place-order flow (reserve inventory, charge card, schedule shipment). Two-Phase Commit makes everyone agree before anyone commits; a saga commits each local step immediately and undoes earlier steps with compensating actions if a later one fails. The email covers 2PC in depth and introduces sagas; the rest is on the web post.

## Key takeaways

- 2PC keeps data consistent by making everyone wait; sagas keep things moving by allowing temporary inconsistency.
- In 2PC participants hold locks from their "yes" vote until the final decision; if the coordinator dies in between, they are stuck in doubt and cannot safely commit or abort alone.
- 2PC needs every participant online and its latency is two round trips gated on the slowest participant, which makes it a poor fit across independent microservices.
- The fix that won is running 2PC over consensus groups (Paxos or Raft), as Google Spanner does, so the coordinator is not a single point of failure; three-phase commit never caught on because its assumptions fail under partitions.
- 2PC is still fine inside systems you own end to end: XA, PostgreSQL `PREPARE TRANSACTION`, JTA.
- Sagas use compensating transactions that semantically undo committed steps (refund the card, release the stock) rather than database rollbacks.

## Worth learning next

- Orchestrated vs choreographed sagas with Kafka and the outbox pattern
- Designing idempotent compensating actions for payments

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/saga-pattern-vs-two-phase-commit
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fc28e52a97385)
