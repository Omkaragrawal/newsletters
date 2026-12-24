---
title: "Safe Database Rollback Starts Before Deployment"
source: "System Design Classroom"
date: 2026-07-25
topic: databases
tags: [migrations, expand-contract, zero-downtime, feature-flags, backfill]
link: "https://newsletter.systemdesignclassroom.com/p/safe-database-rollback-starts-before-deployment"
gmail_thread: "19f99295ac1c7464"
---

## Summary

Raul Junco explains why rolling back application code does not roll back the database: once version 2 has migrated the schema and users have written new data, version 1 may no longer read it. Down migrations restore shape but not lost data, so the real question is whether old and new code can both work with every intermediate schema state. The post covers classifying changes by compatibility, expand-migrate-contract, separating deployment from release with feature flags, making dual writes and backfills failure-safe, recovering from corrupted data, observing migrations, and a pre-deployment checklist.

## Key takeaways

- Application rollback is not database rollback: ask "can both app versions work with every intermediate database state?" instead of "can I reverse this SQL?".
- Down migrations are unreliable in production: dropping a new column loses every value written to it, and shrinking VARCHAR(100) to VARCHAR(20) truncates data that widening it back will not restore.
- Risk depends on deployment timing, not just the SQL: a new required column breaks during a rolling deploy while v1 still inserts without it, and a new enum value written by v2 can't be read by v1.
- Split breaking changes into expand (add the new column), migrate (dual-write, read new with fallback to old, backfill), and contract (switch to the new column only); drop the old column in a later deploy after a rollback window.
- Backfills must be idempotent, restartable, bounded in batches, observable and safe to pause; a WHERE condition that skips already-migrated rows makes reruns safe.
- Dual writes are atomic only inside one transaction on one database; across tables in different stores or services they become a distributed consistency problem.
- Feature flags decouple deploy from release so you can switch off new behaviour without reverting the schema, but they don't repair bad data and must still respect version compatibility.
- When data is already wrong, prefer a compensating forward migration; if information is gone, restore a backup into a separate environment and repair only the affected rows rather than a full restore that wipes later valid writes.
- Monitor migrations for locks, blocked queries, replication lag and errors, and backfills for processed, remaining and failed rows; verify with queries before dropping anything.

## Packages and tools

- [TimescaleDB](https://github.com/timescale/timescaledb) — PostgreSQL extension for time-series data; 2.27 adds bloom filters to skip decompressing irrelevant batches on updates, deletes and upserts (from the sponsor note). · area: databases-orms

## Worth learning next

- Running expand-contract migrations with a Node.js migration tool (Knex, Prisma, node-pg-migrate) during rolling Kubernetes deploys.
- Using CDC (Debezium on Kafka) as a source of truth for repairing data after a bad migration.
- Postgres lock levels taken by common ALTER TABLE statements.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/safe-database-rollback-starts-before-deployment
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f99295ac1c7464)
