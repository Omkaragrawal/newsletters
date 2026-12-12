---
title: "Zero-Downtime Database Migrations: 12 Common Changes Explained Step by Step"
source: "System Design Nuggets"
date: 2026-12-01
topic: databases
tags: [migrations, postgres, expand-contract, locking, zero-downtime]
link: "https://designgurus.substack.com/p/the-complete-guide-to-database-schema"
gmail_thread: "1a2322b58c066c99"
---

## Summary

Explains why "harmless" schema migrations cause outages (lock queues, table rewrites, long transactions, code/schema version skew, replication lag, irreversibility) and the discipline that prevents them: small, backward-compatible, reversible steps using expand and contract, deployed in the right order relative to application code. The email covers the mechanics and the first recipe; the remaining recipes are on the web post.

## Key takeaways

- The danger is often acquiring the lock, not running the DDL: an `ALTER TABLE` waiting behind a slow query makes every new query queue behind it. Always `SET lock_timeout` (2-5 s) and `statement_timeout` on migration sessions and retry with backoff.
- Some changes rewrite the whole table (incompatible type changes, volatile defaults on older versions). PostgreSQL 11+ adds a column with a constant default without a rewrite; MySQL 8 has `INSTANT` for many column adds. Check your exact version's docs.
- Monitor the oldest open transaction: an idle-in-transaction bug can stall migrations for hours. Large migrations also flood WAL/binlog and lag replicas.
- Compatibility rule: the schema must work with both the previous and next app version at every moment. Safe: nullable columns, new tables, indexes, constraints existing data satisfies. Unsafe: drops, renames, incompatible type changes, new NOT NULL that old code violates.
- Expand (add new structure), migrate (dual-write, backfill, verify, switch reads), contract (drop only after no running code or rollback target uses it), each as a separate deploy.
- Migrations are versioned with the code, applied by the pipeline separately from the app deploy, small, guarded (`IF NOT EXISTS`), and tested against production-sized data.

## Links

- [Zero-Downtime Database Migrations: 12 Common Changes Explained Step by Step](https://designgurus.substack.com/p/the-complete-guide-to-database-schema) — The article itself, which has no outbound links. The free part explains lock queues, table rewrites, long transactions, version skew and replication lag, the expand and contract method and the first recipe (adding a column); recipes 2 to 12 are for paid subscribers.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Open-source relational database; the article covers ACCESS EXCLUSIVE locks on ALTER TABLE, lock_timeout and statement_timeout, and rewrite-free constant defaults from version 11. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Open-source relational database; version 8 can add many columns with ALGORITHM=INSTANT without a table copy. · area: databases-orms

## Worth learning next

- Running migrations safely from a Node.js pipeline (Knex/Prisma/node-pg-migrate) with lock and statement timeouts.
- `CREATE INDEX CONCURRENTLY` and `NOT VALID` + `VALIDATE CONSTRAINT` patterns in Postgres.

## Source

- Issue on the web: https://designgurus.substack.com/p/the-complete-guide-to-database-schema
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2322b58c066c99)
