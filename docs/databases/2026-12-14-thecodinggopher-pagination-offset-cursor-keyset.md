---
title: "Pagination: Offset vs Cursor vs Keyset"
source: "The Coding Gopher"
date: 2026-12-14
topic: databases
tags: [pagination, sql, postgres, indexing, api-design]
link: "https://thecodinggopher.substack.com/p/pagination-offset-vs-cursor-vs-keyset"
gmail_thread: "1a2713565ae9d4c4"
---

## Summary

Offset pagination skips rows to reach a page, keyset pagination continues from the last row returned, and cursor pagination wraps that keyset position in an opaque token for API clients. The post shows why OFFSET gets slower with depth and drifts when rows are inserted or deleted, how a keyset query with a matching index costs the same on page 5,000 as on page 1, and how to page backwards and avoid expensive counts.

## Key takeaways

- Keyset pagination uses `WHERE (created_at, id) < (:last_ts, :last_id) ORDER BY created_at DESC, id DESC LIMIT 20` with an index on `(created_at DESC, id DESC)`: one B-tree seek per page, constant cost at any depth.
- `OFFSET n` reads and discards n rows even with an index, so page 5,000 of 20 rows reads 100,000 entries.
- Offsets drift: inserts duplicate the last item of the previous page and deletes silently skip rows, which is a correctness bug for jobs that must process every record.
- Always add a unique tiebreaker (id) to both ORDER BY and WHERE; if the ORM can't use the index with row-value comparison, expand it to `a < x OR (a = x AND b < y)`.
- Public APIs should expose an opaque, ideally signed, cursor (Stripe's `starting_after`, Slack's `next_cursor`), so the sort key or encoding can change without breaking clients.
- Skip exact totals: fetch `LIMIT 21` to know whether a next page exists, and show an estimate (Postgres `pg_class.reltuples`) instead of `count(*)`.

## Links

- [Pagination: Offset vs Cursor vs Keyset](https://thecodinggopher.substack.com/p/pagination-offset-vs-cursor-vs-keyset) — The post itself, with no outbound content links beyond course promotion; it covers offset cost and drift, keyset queries and indexes, opaque cursors for APIs, backward paging and counting.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Supports row-value comparison for keyset queries and keeps a row estimate in `pg_class.reltuples` · area: databases-orms

## Worth learning next

- Implementing signed cursors in a Node.js API (base64 plus HMAC)
- Keyset pagination in Prisma, Knex or TypeORM
- Batch backfills over large Postgres tables using keyset loops

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/pagination-offset-vs-cursor-vs-keyset
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2713565ae9d4c4)
