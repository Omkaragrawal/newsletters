---
title: "One iPhone, Two Buyers: The Race Condition"
source: "Better Engineering from Better Engineers"
date: 2026-12-13
topic: databases
tags: [race-conditions, concurrency, inventory, system-design-interview]
link: "https://betterengineers.substack.com/p/one-iphone-two-buyers-the-race-condition"
gmail_thread: "1a26f25000248f98"
---

## Summary

A short interview-style piece (with a one-minute video) on overselling the last item in stock. Reading stock and then decrementing in two steps lets two concurrent buyers both see stock 1 and both win. The fix is a single conditional UPDATE and checking how many rows it changed.

## Key takeaways

- Never check stock and decrement it in separate steps: `UPDATE products SET stock = stock - 1 WHERE id = ? AND stock > 0` makes the check and the write one atomic operation.
- Use rows affected as the verdict: 1 row means this request got the item, 0 means sold out. No application-level lock is needed.
- The bug lives in the check-then-act gap, where another request reads stale data.
- Pessimistic locks or explicit transactions also work, but the single conditional update is the simplest and fastest for a single-row counter.

## Links

- [One iPhone, Two Buyers: The Race Condition](https://betterengineers.substack.com/p/one-iphone-two-buyers-the-race-condition) — The post itself, read from the email: the check-then-act race behind overselling, the atomic conditional UPDATE fix, and an interview cheat sheet. It has no outbound content links.

## Worth learning next

- The same pattern in your ORM (Prisma/Sequelize/TypeORM raw update with a condition and affected-row count) and in Redis (DECR with a guard or a Lua script).
- When a single-row counter becomes a hot row under flash-sale load, and how sharded counters or reservation queues help.

## Source

- Issue on the web: https://betterengineers.substack.com/p/one-iphone-two-buyers-the-race-condition
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26f25000248f98)
