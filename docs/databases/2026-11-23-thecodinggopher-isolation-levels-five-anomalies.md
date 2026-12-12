---
title: "Isolation Levels Explained: The 5 Anomalies Every Engineer Should Know"
source: "The Coding Gopher"
date: 2026-11-23
topic: databases
tags: [postgres, mysql, transactions, isolation-levels, concurrency]
link: "https://thecodinggopher.substack.com/p/database-isolation-levels-anomalies"
gmail_thread: "1a20510532ea2bba"
---

## Summary

A walkthrough of the five concurrency anomalies that matter in practice (dirty read, non-repeatable read, phantom, lost update, write skew), which isolation level stops each one in Postgres and MySQL InnoDB, and fixes that work at any level. The key point is that neither database's default level prevents every anomaly, and these bugs only appear under concurrency.

## Key takeaways

- Defaults differ: Postgres uses READ COMMITTED, InnoDB uses REPEATABLE READ. Postgres never allows dirty reads, even if you ask for READ UNCOMMITTED.
- Postgres REPEATABLE READ is snapshot isolation, so it also prevents phantoms; InnoDB uses snapshots for plain SELECTs and gap locks for locking reads.
- Lost updates: Postgres REPEATABLE READ raises a serialization error on the second writer; InnoDB REPEATABLE READ silently overwrites.
- Isolation-independent fixes for lost updates: `SET x = x + 1` in SQL, `SELECT ... FOR UPDATE`, or optimistic locking with a version column (`WHERE version = n`).
- Write skew (e.g. two doctors both going off call) is only stopped by SERIALIZABLE, explicit locks on the rows you read, or a DB constraint (unique index, exclusion constraint).
- Postgres SERIALIZABLE uses SSI: no blocking, but it aborts with SQLSTATE 40001, so the app must have a retry loop.

## Links

- [Isolation Levels Explained: The 5 Anomalies Every Engineer Should Know](https://thecodinggopher.substack.com/p/database-isolation-levels-anomalies) — The article itself; it has no outbound references. It demonstrates dirty reads, non-repeatable reads, phantoms, lost updates and write skew with concrete transactions, maps each to the isolation levels that prevent it in Postgres and MySQL InnoDB, and gives fixes such as atomic updates, row locks, version columns, constraints and serializable retries.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Defaults to READ COMMITTED; REPEATABLE READ is snapshot isolation and SERIALIZABLE uses SSI with 40001 aborts. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Its InnoDB engine defaults to REPEATABLE READ, mixing snapshots for plain reads with gap locks for locking reads. · area: databases-orms
- [CockroachDB](https://www.cockroachlabs.com/) — Distributed SQL database mentioned for running at SERIALIZABLE by default. · area: databases-orms

## Worth learning next

- Implementing a generic retry-on-40001 wrapper for transactions in a Node.js data layer (pg / Prisma / Knex).
- Optimistic vs pessimistic locking patterns for payment and balance updates.
- How CockroachDB and other distributed SQL databases default to serializable.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/database-isolation-levels-anomalies
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20510532ea2bba)
