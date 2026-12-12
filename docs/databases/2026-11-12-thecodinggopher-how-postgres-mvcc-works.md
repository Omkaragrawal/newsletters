---
title: "How Postgres MVCC Actually Works"
source: "The Coding Gopher"
date: 2026-11-12
topic: databases
tags: [postgresql, mvcc, vacuum, isolation-levels, indexing]
link: "https://thecodinggopher.substack.com/p/how-postgres-mvcc-actually-works"
gmail_thread: "1a1cc6b933501e1b"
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

## Links

- [How Postgres MVCC Actually Works](https://thecodinggopher.substack.com/p/how-postgres-mvcc-actually-works) — The article itself, which has no outbound content links: it shows how xmin/xmax and snapshots decide row visibility, why updates leave dead tuples that VACUUM must clean, how HOT updates skip index writes, and how undo-log engines differ.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database whose MVCC design the post explains, including autovacuum settings and the pg_stat_activity and pg_stat_user_tables views · area: databases-orms
- [pageinspect](https://www.postgresql.org/docs/current/pageinspect.html) — Postgres extension for looking at raw page and tuple contents, including old row versions · area: databases-orms
- [pg_repack](https://github.com/reorg/pg_repack) — Rebuilds a bloated table online without the exclusive lock VACUUM FULL takes · area: databases-orms
- [MySQL InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-storage-engine.html) — MySQL storage engine used as the undo-log contrast; its history list length metric is mentioned · area: databases-orms
- [Oracle Database](https://www.oracle.com/database/) — Named as another engine that updates in place and keeps old versions in undo · area: databases-orms

## Worth learning next

- Tuning autovacuum per table and monitoring bloat in production Postgres.
- Postgres isolation levels and how they affect Node.js transaction code (e.g. retrying serialization failures).

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-postgres-mvcc-actually-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1cc6b933501e1b)
