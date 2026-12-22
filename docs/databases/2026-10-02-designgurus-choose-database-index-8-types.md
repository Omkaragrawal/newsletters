---
title: "How to Choose a Database Index: 8 Types and Their Trade-offs"
source: "System Design Nuggets"
date: 2026-10-02
topic: databases
tags: [indexing, b-tree, postgresql, query-performance, system-design-interview]
link: "https://designgurus.substack.com/p/database-indexing-in-system-design"
gmail_thread: "1a0fa4915db74d03"
---

## Summary

A guide to eight index types for system design interviews, each with its mechanism, the queries it serves and its write cost. The email covers why indexes work, B-tree, hash and the start of composite indexes; the remaining types (through bitmap) are on the web post.

## Key takeaways

- Every index adds write cost: a table with fifteen indexes writes to sixteen places on each insert, and an index that is rarely read but always updated is a net loss.
- B-tree is the default: it serves equality, ranges, `ORDER BY` without a sort step, and prefix `LIKE 'abc%'` (not `'%abc'`).
- Low-cardinality columns such as `status` gain little from a B-tree; the planner often prefers a sequential scan over random I/O for a third of the table.
- Hash indexes give O(1) equality lookups (session tokens, cache keys) but no ranges, ordering or prefix search, so a B-tree is usually chosen anyway unless the table is huge.
- A composite index on `(user_id, created_at)` serves "orders for a user, newest first" in one structure; column order matters.
- Note: the post says a B-tree over a million rows has about log2(1,000,000) ≈ 20 levels. Real B-trees have hundreds of keys per node, so a lookup touches about 3 to 4 levels; the order-of-magnitude point stands, the depth figure does not.

## Worth learning next

- Composite index column order and `EXPLAIN ANALYZE` in PostgreSQL
- Partial and covering (`INCLUDE`) indexes

## Source

- Issue on the web: https://designgurus.substack.com/p/database-indexing-in-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fa4915db74d03)
