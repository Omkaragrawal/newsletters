---
title: "Refactoring Databases Is a Different Animal"
source: "System Design Classroom"
date: 2026-03-14
topic: databases
tags: [expand-contract, schema-evolution, migrations, dual-writes, zero-downtime, postgresql]
link: "https://newsletter.systemdesignclassroom.com/p/refactoring-databases-is-a-different-animal"
gmail_thread: "19cec3615dfddb7a"
---

## Summary

Explains why schema changes are riskier than code refactors: a shared database is read and written by mobile apps, admin tools, background jobs and analytics pipelines that all deploy on their own schedules. Using the example of splitting a `FullName` column into `FirstName` and `LastName`, it walks through the Expand / Contract pattern (expand, transition with dual writes, contract), where to keep the two shapes in sync, how indexes and constraints follow the same lifecycle, how to backfill large tables in batches, and why the hardest part is organisational follow-through.

## Key takeaways

- Never ship a breaking schema change in one step: add the new structure (expand), keep old and new in sync while consumers move (transition), and only then drop the old structure (contract).
- During transition, keep both representations consistent; dual writes inside one database transaction stay atomic, but dual writes across systems (two databases, or DB plus an event) need a transactional outbox or CDC instead.
- Rule of thumb for where to sync: if many heterogeneous clients write the table, use database-level triggers or generated columns; if one service owns the write path, application-level dual writes are simpler and more visible (triggers add latency on hot tables).
- Indexes, unique/check constraints and foreign keys go through the same lifecycle; in PostgreSQL use `CREATE INDEX CONCURRENTLY` and add constraints `NOT VALID` first, then `VALIDATE` them, to avoid blocking writes.
- Backfill big tables in small batches with a resumable background job and progress tracking; one `UPDATE` over millions of rows can lock the table, bloat the WAL and stall other workloads.
- Remove the old column on evidence (query logs, app logs, feature flags), keep a rollback path while both schemas exist, and schedule the contract phase explicitly so compatibility layers don't linger for years.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database used for the examples (concurrent index creation, `NOT VALID` constraints). · area: databases-orms

## Worth learning next

- Running expand/contract migrations from Node.js with a migration tool (Knex, Prisma Migrate, node-pg-migrate) plus feature flags for read switching.
- Transactional outbox and Debezium-style CDC for keeping data consistent across services during migrations.
- PostgreSQL locking during DDL: which `ALTER TABLE` forms take an `ACCESS EXCLUSIVE` lock and how `lock_timeout` helps.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/refactoring-databases-is-a-different-animal
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cec3615dfddb7a)
