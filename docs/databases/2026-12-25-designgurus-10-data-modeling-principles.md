---
title: "The $12 Burger With a $15 Receipt: 10 Data Modeling Principles"
source: "System Design Nuggets"
date: 2026-12-25
topic: databases
tags: [data-modeling, sql, normalization, databases]
link: "https://designgurus.substack.com/p/10-principles-of-data-modeling-every"
gmail_thread: "1a2ab5c4433fc3a2"
---

## Summary

Ten data-modelling principles, taught through a food-delivery app whose old receipts started showing today's menu price because orders looked prices up from the menu table instead of storing what the customer paid. The email carries the opening story and the first two principles (state each table's grain; store each fact in one place) before the paywall; the full post also promises guidance on rejecting bad data, staying fast at scale, SQL examples and interview phrasing.

## Key takeaways

- Store what happened, not just what things cost now: an order that reads the current menu price rewrites history when the price changes, corrupting receipts, refunds and closed-month revenue. Copy the price paid onto the order line at write time. Data outlives code, so first-day schema decisions last for years.
- Define each table's grain by finishing "one row is one ..."; if the sentence needs "or", the table does two jobs.
- Fan-out joins silently inflate totals: joining orders to two dishes and two payments gives four rows and doubles the paid sum. Aggregate each child table per order first, then join the aggregates.
- Give each fact one home and reference it by id (normalization); the test is "if this value changes, how many rows must I update?" and the answer should be one.
- Use JSON columns only for per-row details you rarely search (such as chosen dish options); anything you filter, join or report on gets a real column. If you store both derived totals and line items, decide which is the source of truth.

## Links

- [The $12 Burger With a $15 Receipt: 10 Data Modeling Principles](https://designgurus.substack.com/p/10-principles-of-data-modeling-every) — The full post with all ten principles; the email stops after principle 2. (not read: from issue text)

## Worth learning next

- Snapshotting vs referencing in order and payment schemas (price, tax, currency and address captured at order time), which matters for fintech and loan systems too.
- Detecting fan-out in ORM queries (Prisma, Sequelize, TypeORM) and when to aggregate in a subquery or CTE.

## Source

- Issue on the web: https://designgurus.substack.com/p/10-principles-of-data-modeling-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2ab5c4433fc3a2)
