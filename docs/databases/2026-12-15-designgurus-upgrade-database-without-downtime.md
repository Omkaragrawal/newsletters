---
title: "How to Upgrade a Database Without Taking It Down"
source: "System Design Nuggets"
date: 2026-12-15
topic: databases
tags: [postgres, logical-replication, blue-green, zero-downtime, mysql]
link: "https://designgurus.substack.com/p/how-to-upgrade-a-database-without"
gmail_thread: "1a27a97f52aab9a0"
---

## Summary

A playbook for major-version database upgrades (for example PostgreSQL 15 to 18) where the upgrade itself is rarely what hurts: cold caches, missing planner statistics, incompatible extensions and the lack of a way back are. It compares in-place `pg_upgrade`, upgrading replicas first (MySQL) and blue-green with logical replication, then gives a seven-step PostgreSQL runbook with the commands, a scripted cutover with an abort limit, reverse replication for rollback, what replication leaves behind, and notes for MySQL 8.0 to 8.4 and Amazon RDS Blue/Green.

## Key takeaways

- Set up reverse replication during the cutover pause (new database publishes, old subscribes with `copy_data = false`) so rollback stays possible after the first write on the new version; without it, the first new write is the point of no return.
- Sync sequences during the pause (`setval(last_value + 10000)` generated from `pg_sequences`): logical replication copies rows but not counters, so the first insert otherwise fails with a duplicate key.
- Find tables without a primary key first: publishing them with no replica identity makes updates and deletes fail on production.
- Watch the replication slot: unconfirmed WAL piles up on the old primary's disk if the subscriber stalls, so alert on lag and disk and freeze schema changes, which logical replication doesn't copy.
- Cutover script: PgBouncer `PAUSE` (transaction pooling), disable logins for writers, wait for the slot to confirm the last LSN, sync sequences, reverse replication, repoint, `RESUME`; abort if not resumed within a set limit such as 30 seconds.
- Run `ANALYZE` on the new side and warm it with shadow reads, compare row counts and checksums, and keep the old database a full business cycle.
- RDS Blue/Green switches over in about 5 seconds and rolls back on timeout, but replication stops after a successful switchover, so the way back is still yours.

## Links

- [PostgreSQL versioning policy](https://www.postgresql.org/support/versioning/) — Supported major versions and end-of-life dates; 14 has dropped off and 15 ends in November 2027. (not read: from issue text)
- [MySQL 8.0 release notes (Oracle)](https://docs.oracle.com/cd/E17952_01/mysql-8.0-relnotes-en/index.html) — Cited for MySQL 8.0 reaching end of life in April 2026. (not read: from issue text)
- [pg_upgrade (PostgreSQL docs)](https://www.postgresql.org/docs/current/pgupgrade.html) — In-place major upgrade tool; in `--link` mode the old cluster isn't safe to use once the new server starts. (not read: from issue text)
- [pg_createsubscriber (PostgreSQL docs)](https://www.postgresql.org/docs/current/app-pgcreatesubscriber.html) — Converts a physical replica into a logical subscriber (PostgreSQL 17+, same major version on both sides). (not read: from issue text)
- [Logical replication restrictions (PostgreSQL docs)](https://www.postgresql.org/docs/current/logical-replication-restrictions.html) — What logical replication doesn't carry (schema, sequences, large objects), and the PostgreSQL 19 sequence sync. (not read: from issue text)
- [Upgrading a replication topology (MySQL 8.4 docs)](https://dev.mysql.com/doc/refman/8.4/en/replication-upgrade.html) — Upgrade all replicas before the source. (not read: from issue text)
- [Downgrading MySQL (MySQL 8.4 docs)](https://dev.mysql.com/doc/refman/8.4/en/downgrading.html) — Going back from 8.4 only works by dump and load or replication. (not read: from issue text)
- [Amazon RDS Blue/Green Deployments reduces downtime (AWS What's New)](https://aws.amazon.com/about-aws/whats-new/2026/01/amazon-rds-blue-green-deployments-reduces-downtime) — Announcement that switchover typically takes five seconds or less in a single region. (not read: from issue text)
- [Switching a blue/green deployment (Amazon RDS docs)](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments-switching.html) — RDS runs guardrail checks, stops writes on both sides, waits for green to catch up and swaps names and endpoints; on timeout (30 to 3,600 s, default 300) it rolls everything back. Afterwards replication stops and the old instances stay read-only with an `-old` suffix.
- [How do you run blue/green databases and practice failover (Design Gurus)](https://www.designgurus.io/answers/detail/how-do-you-run-bluegreen-databases-and-practice-failover) — A shorter version of the pattern with a failover checklist. (not read: from issue text)
- [The complete CI/CD guide (System Design Nuggets)](https://designgurus.substack.com/p/the-complete-cicd-guide-pipeline) — Intro to pipelines and deployment strategies such as blue-green. (not read: from issue text)

## Packages and tools

- [pg_upgrade](https://www.postgresql.org/docs/current/pgupgrade.html) — PostgreSQL in-place major upgrade, with `--check` to find incompatibilities · area: databases-orms
- [pg_createsubscriber](https://www.postgresql.org/docs/current/app-pgcreatesubscriber.html) — Turns a physical replica into a logical one to skip the initial copy · area: databases-orms
- [PgBouncer](https://www.pgbouncer.org/) — Connection pooler whose PAUSE/RESUME queues queries during cutover · area: databases-orms
- [MySQL Shell](https://dev.mysql.com/doc/mysql-shell/8.4/en/) — Includes the upgrade checker run before moving 8.0 to 8.4 · area: databases-orms
- [Amazon RDS Blue/Green Deployments](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/blue-green-deployments.html) — Managed green copy, sync and endpoint swap with automatic rollback on timeout · area: devops-infra
- [Debezium](https://debezium.io/) — CDC reader that needs a new slot and starting point after the upgrade · area: messaging-queues

## Worth learning next

- PostgreSQL logical replication: publications, subscriptions, replica identity
- Rehearsing a PgBouncer PAUSE/RESUME cutover in Docker Compose
- RDS Blue/Green for Postgres and what it doesn't cover

## Source

- Issue on the web: https://designgurus.substack.com/p/how-to-upgrade-a-database-without
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27a97f52aab9a0)
