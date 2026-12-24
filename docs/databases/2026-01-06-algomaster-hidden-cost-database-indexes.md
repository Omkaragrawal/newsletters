---
title: "The Hidden Cost of Database Indexes"
source: "AlgoMaster"
date: 2026-01-06
topic: databases
tags: [indexing, postgresql, query-planner, replication, write-performance]
link: "https://blog.algomaster.io/p/the-hidden-cost-of-database-indexes"
gmail_thread: "19b9188296b2c698"
---

## Summary

"Just add an index" fixes slow reads but every index has a running cost. The post goes through each one: every INSERT, UPDATE and DELETE must also update every B-tree index; indexes take 10 to 30 percent of the table size each and can exceed the table in total; page splits fragment them over time; unused "zombie" indexes keep slowing writes; index-heavy tables make replicas lag during bulk writes; and overlapping indexes confuse the query planner. It ends with when not to index and a set of guidelines, with PostgreSQL queries for checking index size and usage.

## Key takeaways

- A table with five indexes turns each INSERT into six writes; an UPDATE to an indexed column is effectively a delete plus an insert in that index.
- Find indexes that are never used with `pg_stat_user_indexes` where `idx_scan = 0` (excluding primary keys), but check the time window, read-replica traffic and constraint-backing indexes before dropping one, and keep the `CREATE INDEX` statement.
- Bulk inserts into index-heavy tables multiply the change stream replicas must replay, which shows up as replication lag.
- Rebuild fragmented indexes with `REINDEX`; `REINDEX CONCURRENTLY` avoids blocking but takes longer.
- Skip indexes on low-cardinality columns (90 percent "active" means a scan is faster), small tables, write-heavy tables that are rarely queried, and columns that change constantly.
- Wrapping a column in a function (`YEAR(created_at)`) prevents index use; rewrite as a range or create an expression index.
- One composite index ordered by your filters (`user_id, created_at, status`) usually beats three single-column indexes; match index count to the read/write ratio (read-heavy: more; write-heavy, 70 percent writes or more: minimal).
- Measure with `EXPLAIN ANALYZE` before adding, audit about quarterly, keep statistics fresh, and test index changes under load.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — The examples use its `pg_stat_user_indexes`, `pg_relation_size`, `REINDEX CONCURRENTLY` and expression indexes · area: databases-orms

## Worth learning next

- Run the unused-index query against a staging copy of a production database and check each hit against replica and monthly-report traffic.
- Study how PostgreSQL HOT updates and fill factor reduce index write cost for frequently updated rows.
- Practise reading `EXPLAIN ANALYZE` output to see why the planner picked one index over another.

## Source

- Issue on the web: https://blog.algomaster.io/p/the-hidden-cost-of-database-indexes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b9188296b2c698)
