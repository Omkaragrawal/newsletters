---
title: "Day 193: Cross-Partition Transactions"
source: "System Design Course (systemdr)"
date: 2026-12-03
topic: system-design
tags: [two-phase-commit, distributed-transactions, consistency, partitioning]
link: "https://sdcourse.substack.com/p/day-193-cross-partition-transactions"
gmail_thread: "1a23b0dacaad5e4f"
---

## Summary

A course lesson on making a multi-key write all-or-nothing across partitions with two-phase commit, motivated by a distributed trace that loses a span when one partition crashes mid-write. It explains the protocol's two phases, the durable "prepare" promise, and the key insight that a transaction is decided the moment the coordinator fsyncs its decision log. The email version is truncated before the recovery and dashboard sections.

## Key takeaways

- Per-key tunable consistency says nothing about two keys on two machines changing together; that needs a cross-partition protocol.
- Phase 1 (prepare): each partition validates its slice (no lock conflicts, invariants hold), writes operations and locks to disk, and votes YES. A YES is a durable promise that survives reboots.
- Phase 2: all YES means COMMIT; any NO or timeout means ABORT.
- The commit point is the fsync of the decision log row, not when partitions apply writes; everything after is delivery, which can be retried indefinitely.
- The crashes that matter: a participant dying after voting YES (must honour the promise on restart) and a coordinator dying after deciding (participants hold locks until the decision is recovered).
- Example invariant workload: moving quota between tiers while the total stays fixed.

## Links

- [Day 193: Cross-Partition Transactions](https://sdcourse.substack.com/p/day-193-cross-partition-transactions) — The lesson itself, which has no outbound links; the free preview explains two-phase commit (credited to Jim Gray's 1978 notes) and the decision-log commit point, and the recovery and dashboard parts are for paid subscribers.

## Worth learning next

- Why most microservice systems use sagas and the transactional outbox instead of 2PC, and when 2PC is still right.
- How Postgres `PREPARE TRANSACTION` works and its operational risks (orphaned prepared transactions).

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-193-cross-partition-transactions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23b0dacaad5e4f)
