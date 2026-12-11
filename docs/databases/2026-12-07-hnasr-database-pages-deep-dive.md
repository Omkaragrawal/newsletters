---
title: "Database Pages - A deep dive"
source: "Hussein Nasser"
date: 2026-12-07
topic: databases
tags: [postgres, storage-engines, database-internals, mvcc]
link: "https://hnasr.substack.com/p/database-pages-a-deep-dive"
---

## Summary

Explains why almost every database stores tables, indexes and other objects as fixed-size pages, and how those pages move between disk, the OS cache and the database's buffer pool. It contrasts row, column, document and graph layouts inside a page, weighs small versus large page sizes, and walks through the PostgreSQL 8KB heap page layout with some criticism of its design choices.

## Key takeaways

- Reads and writes happen a page at a time: a row lookup pulls the whole page into the buffer pool, so narrow rows mean more useful rows per I/O (great for index range scans).
- Writes update the page in memory and append a WAL record; the dirty page can absorb more writes before it is flushed, cutting I/O.
- Row stores pack whole rows per page (good for OLTP writes); column stores pack one column's values per page (good for OLAP aggregates like SUM).
- Default page sizes: Postgres 8KB, SQL Server 8KB, Oracle 8KB, MySQL InnoDB 16KB, MongoDB WiredTiger 32KB. Smaller pages read faster but carry more header overhead; larger pages reduce splits but make cold reads costlier.
- A simple on-disk scheme is one file per table as an array of pages: page N lives at offset N x page_size.
- Postgres page = 24-byte header, array of 4-byte item pointers, tuples, and a "special" area used by B-tree pages for sibling links.
- The item-pointer indirection enables HOT (heap-only tuple) updates: a new tuple version in the same page is reached via the old pointer, so indexes need no update. Downside: pointer overhead grows with many small tuples.
- If a query reads many pages to do a little work, revisit the data model.

## Worth learning next

- Postgres MVCC, vacuum and table bloat, and how fillfactor affects HOT updates.
- How B-tree index pages split and how that relates to UUID vs sequential primary keys.
- Buffer pool sizing (shared_buffers, effective_cache_size) for Postgres on AWS RDS.
