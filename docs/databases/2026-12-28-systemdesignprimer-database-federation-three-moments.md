---
title: "Database Federation: Why One Query Sees Three Different Moments"
source: "System Design Primer"
date: 2026-12-28
topic: databases
tags: [database-federation, consistency, snapshots, distributed-systems, data-engineering]
link: "https://systemdesignprimer.substack.com/p/database-federation-why-one-query"
gmail_thread: "1a2baea3d0dca60c"
---

## Summary

A lesson on the hidden consistency gap in database federation, where one engine (Trino, Postgres foreign data wrappers) joins several independent databases at query time without copying data. Each source takes its own snapshot when its read starts, so a single join can see different moments and report orphan rows that vanish on refresh. The fix is to pin every source to one past timestamp T, which trades freshness for consistency; the lesson then covers four ways that pin silently breaks in production, how skew shows up on dashboards, and how federation relates to MVCC, CDC and clock synchronisation.

## Key takeaways

- Federation gives you one SQL surface but not one clock: each source snapshots independently, and the gap between the earliest and latest read start is the skew window. At 50 payment commits a second and a 2-second window, expect around 100 rows that exist on only one side; double the window, double the orphans.
- Federated consistency is bought with staleness: pick T before the query (about now minus worst replica lag, plus margin) and make every source read as of T, through table-format time travel (Iceberg, Delta), waiting until each replica has replayed past T, or native timestamp reads (Spanner).
- Two-phase commit coordinates writes, but most federation engines have no equivalent for reads, so each source keeps its own transaction scope.
- Pins break silently: pushed-down fragments on a source that can't read as of T read "now"; retried tasks of a split query read later than their siblings; time-travel retention expires (Spanner keeps old versions about an hour by default) and some systems quietly fall back to newer data; and source clocks that disagree can make a payment appear before its order. Prefer the loud failure.
- Waiting for every replica to pass T can stall on a lagging replica during batch loads, so set a timeout and fail the query: a late error beats quiet skew.
- Skew's signature is a mismatch that fixes itself on rerun (41, then 3, then 0); a real data bug stays put. Log per-source read start times per federated query, watch replica-lag sawtooths, and suspect skew behind small, persistent mismatches against finance totals.
- The cheapest first fix is recording T and each source's actual snapshot in query metadata, without which you can't tell skew from a bug. CDC into one store is the alternative path: one log position and a consistent view, paid for with pipeline delay and another system to run.

## Links

- [Database Federation: Why One Query Sees Three Different Moments](https://systemdesignprimer.substack.com/p/database-federation-why-one-query) — The lesson itself; it refers back to the series' MVCC and CDC lessons and ahead to the clocks act. The email has no other content links. (not read: from issue text)

## Packages and tools

- [Trino](https://trino.io/) — Distributed SQL engine that federates queries across many independent sources. · area: databases-orms
- [postgres_fdw](https://www.postgresql.org/docs/current/postgres-fdw.html) — Postgres foreign data wrapper for querying remote Postgres tables as local ones. · area: databases-orms
- [Apache Iceberg](https://iceberg.apache.org/) — Table format with snapshot time travel, so reads can be pinned to a timestamp. · area: databases-orms
- [Delta Lake](https://delta.io/) — Table format with versioned data and time-travel reads. · area: databases-orms
- [Google Cloud Spanner](https://cloud.google.com/spanner) — Distributed SQL database that supports reads at a chosen past timestamp. · area: databases-orms

## Worth learning next

- Log per-source read start times on your slowest cross-database reconciliation query (for example orders versus payments) and measure the skew window.
- CDC with Debezium into Kafka as the alternative to live federation for reconciliation reports.
- Bounded-staleness and stale reads in Spanner and other timestamp-capable stores.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/database-federation-why-one-query
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2baea3d0dca60c)
