---
title: "15 Trade-offs Every Backend Engineer Should Be Able to Explain in One Sentence"
source: "System Design Nuggets"
date: 2026-12-29
topic: system-design
tags: [trade-offs, caching, indexing, consistency, system-design-interview]
link: "https://designgurus.substack.com/p/15-trade-offs-every-backend-engineer"
gmail_thread: "1a2bff62877e0005"
---

## Summary

Argues that a trade-off is only understood when you can say in one sentence what you chose, what you gained and what you paid, plus the condition that would flip the choice. Using a music-streaming app as the running example, it works through 15 common backend trade-offs; the email covers the first five, on storing and reading data: normalising versus copying data, indexes versus write cost, SQL flexibility versus key-value predictability, consistency versus availability under partition, and cache lifetime as freshness versus load. The email cuts off after the fifth.

## Key takeaways

- State every design choice as chosen / gained / paid, plus what would flip it: "a queue keeps checkout working when the email service is down, and the email may arrive a minute late" beats a four-minute explanation.
- Each index is a second sorted copy the database must keep in step; a table with five indexes does roughly six times the writing, so keep write-heavy, rarely searched tables (like a raw play log) lightly indexed.
- Keep each fact in one place and pay with joins; copy data only when the same join runs on almost every request and you have measured it as slow, and then decide who keeps the copy updated.
- Choose consistency versus availability per feature, not for the whole system: a slightly stale play counter is fine, a wrong subscription status costs money or trust.
- A cache TTL is the freshness trade-off written as a number; pick it by asking who would notice a stale value and after how long, and let users who just changed something bypass or clear the cache.
- A key-value store stays fast at any size only for lookups designed in advance; a new kind of question may need a new table, while SQL answers questions you haven't thought of yet.

## Worth learning next

- Read-your-writes for user-edited data behind a cache (cache invalidation on write, per-user bypass) in a Node.js API.
- DynamoDB single-table design versus Postgres for access patterns you do and don't know in advance.

## Source

- Issue on the web: https://designgurus.substack.com/p/15-trade-offs-every-backend-engineer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bff62877e0005)
