---
title: "SQL Roadmap & Interview Questions You Should Know to Crack the Interview"
source: "AI Engineering Insider"
date: 2026-12-28
topic: databases
tags: [sql, postgres, window-functions, data-modeling, interviews]
link: "https://aiengineeringinsider.substack.com/p/sql-roadmap-and-interview-questions"
gmail_thread: "1a2bb1c520b9d7bb"
---

## Summary

A ten-step SQL study path, from SELECT and filtering through aggregation, joins, CTEs and window functions, functions, DDL/DML and transactions, advanced SQL, data modelling, SQL in production and interview practice. Each step is a glossary of keywords with a one-line meaning and the common trap. The opening argues that SQL interviews are lost not on syntax but on messy data: NULLs, duplicates, ties and gaps, such as a join that fans one order out into three rows and silently inflates every total.

## Key takeaways

- The classic silent bug is join fan-out: joining orders to a one-to-many table multiplies rows, so sums look plausible but are wrong. Find the grain of each table first and aggregate before joining.
- NULL traps worth memorising: `NOT IN` returns nothing if the list contains a NULL (use `NOT EXISTS` as a NULL-safe anti-join), `COUNT(col)` skips NULLs while `COUNT(*)` does not, and `IS NULL` is the only correct test.
- `LAST_VALUE()` returns the current row unless you set the frame (`ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`); `ROW_NUMBER()` is the tool for dedup and top-N per group.
- Production Postgres skills: rank statements by total time with `pg_stat_statements`, find blockers with `pg_blocking_pids()`, fix correlated-column misestimates with `CREATE STATISTICS`, and watch VACUUM and bloat.
- `OFFSET` is slow for deep pages; `ON CONFLICT` gives idempotent upserts; `GENERATE_SERIES` builds a date spine so zero-sale days still appear.
- Interview routine in six steps: clarify, find the grain, sketch the output, build in CTEs, stress the edge cases, then verify and explain out loud.

## Links

- [SQL Roadmap & Interview Questions](https://aiengineeringinsider.substack.com/p/sql-roadmap-and-interview-questions) — The post itself, read from the email; the paid guide link is left out.
- [cracking-sql-interview](https://github.com/aiengineeringinsider/cracking-sql-interview) — The authors' companion repository of SQL interview material. (not read: from issue text)

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — The database most examples assume (JSONB, ON CONFLICT, GENERATE_SERIES, row-level security). · area: databases-orms
- [pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html) — Postgres extension that tracks execution stats per statement. · area: observability
- [pgvector](https://github.com/pgvector/pgvector) — Vector similarity search in Postgres for RAG. · area: databases-orms
- [DuckDB](https://duckdb.org/) — In-process analytics database that queries CSV and Parquet files directly. · area: databases-orms
- [Snowflake](https://www.snowflake.com/) — Cloud data warehouse; supports QUALIFY, billed by compute. · area: databases-orms
- [BigQuery](https://cloud.google.com/bigquery) — Google's warehouse, billed by bytes scanned; partitioning and clustering cut cost. · area: databases-orms

## Worth learning next

- Practise gaps-and-islands, sessionization and overlapping-interval problems in Postgres.
- Enable `pg_stat_statements` on a dev database and read `EXPLAIN ANALYZE` for the top three queries.
- Review isolation levels and when `ON CONFLICT` upserts are safe under concurrency.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/sql-roadmap-and-interview-questions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bb1c520b9d7bb)
