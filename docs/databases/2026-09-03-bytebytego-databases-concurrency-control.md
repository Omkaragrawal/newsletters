---
title: "How Databases Keep Their Sanity with Concurrency Control"
source: "ByteByteGo"
date: 2026-09-03
topic: databases
tags: [concurrency, mvcc, isolation-anomalies, transactions, payments]
link: "https://blog.bytebytego.com/p/how-databases-keep-their-sanity-with"
gmail_thread: "1a067eaa3dfdf62c"
---

## Summary

An article on database concurrency control, opening with a lost update: two simultaneous $10 withdrawals from a $100 account both succeed but leave $90 instead of $80. Free preview only: the email stops after the introduction and outline, which lists how overlapping transactions corrupt data (four anomaly types), pessimistic locking, optimistic locking, how MVCC stopped readers and writers blocking each other, choosing isolation levels, and the technique that made serializable isolation fast enough to use.

## Key takeaways

- Each transaction can be correct on its own and the result still wrong: read-modify-write on the same row without coordination loses updates. This is the normal operating condition of a busy database, not a rare edge case.
- The fixes fall into two families: block up front (pessimistic locks such as `SELECT ... FOR UPDATE`) or proceed and check for conflicts at commit (optimistic locking with a version column).
- MVCC lets readers see a snapshot without blocking writers, and isolation levels decide which anomalies are still allowed.
- For balances, prefer an atomic `UPDATE accounts SET balance = balance - 10 WHERE id = ? AND balance >= 10` or an explicit lock over reading the balance into application code.

## Links

- [How Databases Keep Their Sanity with Concurrency Control](https://blog.bytebytego.com/p/how-databases-keep-their-sanity-with) — The full article (not read: paywall, free preview only).

## Worth learning next

- Postgres isolation levels and Serializable Snapshot Isolation (SSI), including retrying on serialization failures from Node.js.
- Write skew and phantom reads, and which isolation level prevents each.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-databases-keep-their-sanity-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a067eaa3dfdf62c)
