---
title: "ACID vs BASE Databases"
source: "The Coding Gopher"
date: 2026-10-09
topic: databases
tags: [acid, consistency, transactions, eventual-consistency]
link: "https://thecodinggopher.substack.com/p/acid-vs-base"
gmail_thread: "1a11d1ca291895aa"
---

## Summary

An explainer on the two consistency philosophies: ACID promises correctness even at the cost of occasional unavailability, BASE promises availability at the cost of being briefly wrong. The email defines each ACID guarantee and why relational databases pay for it with locking, then stops as it begins describing BASE (free preview only).

## Key takeaways

- Atomicity: all-or-nothing (a transfer debits and credits, or neither). Consistency: transactions only move between valid states, never breaking constraints. Isolation: concurrent transactions behave as if run one at a time. Durability: committed writes survive a crash.
- ACID fits systems where being wrong costs more than being slow: ledgers, orders, inventory, anything touching money.
- Enforcing isolation and atomicity generally means locking, so transactions wait on each other; push scale far enough and correctness competes with throughput.
- BASE emerged at internet-scale companies where one strictly consistent database became the bottleneck; it is the deliberate mirror image of ACID. Neither model is outdated; the choice depends on the cost of a stale or wrong answer.

## Links

- [ACID vs BASE Databases](https://thecodinggopher.substack.com/p/acid-vs-base) — The post itself; its other links are a sponsor slot.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Named as the classic ACID relational database. · area: databases-orms

## Worth learning next

- Isolation levels in Postgres (read committed, repeatable read, serializable) and the anomalies each allows.
- Where a Node.js payments service can accept eventual consistency (notifications, analytics) and where it can't (ledger writes).

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/acid-vs-base
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11d1ca291895aa)
