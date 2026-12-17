---
title: "Database Pages - A deep dive"
source: "Hussein Nasser"
date: 2026-12-07
topic: databases
tags: [postgres, storage-engines, database-internals, mvcc]
link: "https://hnasr.substack.com/p/database-pages-a-deep-dive"
gmail_thread: "1a24e89b012e1d2c"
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

## Links

- [Pages and extents architecture guide (SQL Server)](https://learn.microsoft.com/en-us/sql/relational-databases/pages-and-extents-architecture-guide?view=sql-server-ver16) — Microsoft's reference for how SQL Server stores data in fixed 8 KB pages grouped into 64 KB extents, covering page types, the page layout, off-row storage for large rows, and the pages that track allocation.
- [Database page layout (PostgreSQL docs)](https://www.postgresql.org/docs/current/storage-page-layout.html) — Describes the usual 8KB Postgres page: a 24-byte header with the last WAL position, checksum and free-space offsets, an array of 4-byte item pointers, free space, the tuples, and a special area used only by indexes. It also details the roughly 23-byte tuple header with its transaction ids and the null bitmap.
- [InnoDB file space management (MySQL 5.6 manual)](https://dev.mysql.com/doc/refman/5.6/en/innodb-file-space.html) — The MySQL manual's explanation of how InnoDB allocates disk space: tablespaces made of 16KB pages, grouped into 1MB extents and per-index segments, and how freed space is reclaimed.
- [Tuning page sizes (WiredTiger docs)](https://source.wiredtiger.com/2.5.2/tune_page_sizes.html) — WiredTiger's reference on the per-file settings that control storage layout, including allocation size, maximum internal and leaf page sizes and overflow limits, and how page size trades I/O efficiency against cache use.
- [nsslapd-db-page-size (Oracle docs)](https://docs.oracle.com/cd/E29127_01/doc.111170/e28967/nsslapd-db-page-size-5dsconf.htm) — Oracle Directory Server's man page for the nsslapd-db-page-size setting, which sets database page size between 512 bytes and 64KB with an 8KB default, and explains the cost of pages that are too small or too large.
- [Row vs column databases (video)](https://youtu.be/Vw1fCeD06YI) — Hussein Nasser's video comparing row- and column-oriented storage: rows suit transactional reads and writes, while columns read only the needed columns for analytics but make writes and multi-column fetches costlier.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org) — Relational database whose 8KB heap page layout, item pointers and HOT updates the article walks through · area: databases-orms
- [MySQL InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-storage-engine.html) — MySQL's default storage engine, with 16KB pages · area: databases-orms
- [MongoDB WiredTiger](https://www.mongodb.com/docs/manual/core/wiredtiger/) — MongoDB's storage engine, cited with 32KB pages · area: databases-orms
- [SQL Server](https://www.microsoft.com/en-us/sql-server) — Microsoft's relational database, with 8KB pages grouped into extents · area: databases-orms
- [Oracle Database](https://www.oracle.com/database/) — Relational database cited with an 8KB default block size · area: databases-orms

## Worth learning next

- Postgres MVCC, vacuum and table bloat, and how fillfactor affects HOT updates.
- How B-tree index pages split and how that relates to UUID vs sequential primary keys.
- Buffer pool sizing (shared_buffers, effective_cache_size) for Postgres on AWS RDS.

## Source

- Issue on the web: https://hnasr.substack.com/p/database-pages-a-deep-dive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24e89b012e1d2c)
