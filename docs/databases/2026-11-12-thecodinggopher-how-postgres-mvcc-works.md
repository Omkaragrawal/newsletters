---
title: "How Postgres MVCC Actually Works"
source: "The Coding Gopher"
date: 2026-11-12
topic: databases
tags: [postgresql, mvcc, vacuum, isolation-levels, indexing]
link: "https://thecodinggopher.substack.com/p/how-postgres-mvcc-actually-works"
---

## Summary

Explains Postgres multi-version concurrency control: every UPDATE writes a new tuple version instead of modifying in place, and transaction snapshots decide which version each query sees. It then covers the cost of this design (dead tuples, bloat, VACUUM, transaction ID wraparound) and the HOT-update optimization, and contrasts it with undo-log engines like InnoDB and Oracle.

## Key takeaways

- Each tuple carries hidden `xmin` (creating txn) and `xmax` (deleting txn); UPDATE = stamp `xmax` on the old version + insert a new one. Inspect with `SELECT ctid, xmin, xmax, * FROM t`.
- Visibility: a tuple is visible if its `xmin` committed before your snapshot and its `xmax` did not. Read Committed takes a snapshot per statement, Repeatable Read one per transaction, Serializable adds SSI conflict detection.
- Autovacuum triggers at 50 rows + 20% of the table by default, so huge hot tables need a lower per-table `autovacuum_vacuum_scale_factor`.
- Plain VACUUM only makes space reusable; VACUUM FULL shrinks the file but takes an ACCESS EXCLUSIVE lock (use pg_repack online).
- One long-open or idle-in-transaction session blocks cleanup database-wide; set `idle_in_transaction_session_timeout` and alert on old transactions in `pg_stat_activity`.
- HOT updates skip index writes when no indexed column changes and the page has room: avoid indexing frequently updated columns, lower `fillfactor` (e.g. 85) on update-heavy tables, and track `n_tup_hot_upd` vs `n_tup_upd`.

## Worth learning next

- Tuning autovacuum per table and monitoring bloat in production Postgres.
- Postgres isolation levels and how they affect Node.js transaction code (e.g. retrying serialization failures).
