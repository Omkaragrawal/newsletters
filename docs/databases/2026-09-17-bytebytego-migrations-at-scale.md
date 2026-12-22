---
title: "Migrations at Scale: Changing the Application Engine at 30,000 Feet"
source: "ByteByteGo"
date: 2026-09-17
topic: databases
tags: [migrations, zero-downtime, legacy-migration, data-migration]
link: "https://blog.bytebytego.com/p/migrations-at-scale-changing-the"
gmail_thread: "1a0b00288ae5f5f4"
---

## Summary

The article sets up the core problem of production migrations with a hypothetical online shop that has outgrown its database: order histories load slowly and maintenance drags, but the store cannot go offline while customers keep ordering, changing addresses and requesting refunds. It then covers how migrations work at scale and the strategies that make them efficient; the email carries only the introduction (free preview only).

## Key takeaways

- A large migration means changing a working system while it keeps serving traffic; every intermediate step has to work while normal business continues.
- Copying existing data alone can take days at scale, so a migration plan must handle writes that arrive during the copy.
- Many dependent applications may rely on the component being replaced, so identify exactly what is being replaced and who depends on it before choosing a strategy.

## Links

- [Migrations at Scale: Changing the Application Engine at 30,000 Feet](https://blog.bytebytego.com/p/migrations-at-scale-changing-the) — The full article on migration strategies; the emailed preview stops after the introduction. (not read: from issue text)

## Worth learning next

- Expand-contract (parallel change) schema migrations in Postgres
- Dual writes versus change data capture (Debezium, Kafka) for live data moves
- Shadow reads and verification before cutting over to a new datastore

## Source

- Issue on the web: https://blog.bytebytego.com/p/migrations-at-scale-changing-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b00288ae5f5f4)
